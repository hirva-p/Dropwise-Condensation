# CU_LIS Dataset: Falling-Droplet Detection, Tracking and Segmentation

This folder has the full pipeline for the CU_LIS dropwise-condensation recording. It finds condensate droplets on the tube with YOLOv8 and tracks the ones that fall off. It then segments each falling droplet with Segment Anything (SAM) so its size and shape can be measured.

```
all_frames/ ──► YOLOv8 ──► bounding_boxes/ ──► Tracking ──► falling_droplet_tracks.csv ──► SAM ──► segmented_frames/
 (3,423 jpg)   detect     (1 .txt / frame)                                                        segmented_masks/
```

## Final result

![Segmented falling droplet, frame 70750](segmented_frames/Range_6_frame_70750.jpg)

*Frame 70750, Range 6. The red box is the YOLO detection (confidence 0.83). The green overlay is the SAM mask (SAM score 0.96).*

## Pipeline and scripts

Run the notebooks in this order:

| Step | Notebook | What it does | Main outputs |
|---|---|---|---|
| 1 | `Yolo_Cu_LIS.ipynb` | Trains YOLOv8n on the annotated frames, validates it, then runs inference on every frame. | `detect/train*/`, `bounding_boxes/`, `yolo_frames/` |
| 2 | `Tracks_Cu_LIS.ipynb` | Links falling-droplet boxes across consecutive frames into tracks. Boxes join a track when their horizontal centres stay close and the gaps are short. Records the fall distance, velocity and size of each track. | `falling_droplet_tracks.csv` (134 tracks) |
| 2b | `track_kalman.ipynb` | Alternative tracker using the Ultralytics Kalman filter (`KalmanFilterXYAH`). | `falling_ranges.csv`, `track_detections.csv` |
| 3 | `Segment_Cu_LIS.ipynb` | For each frame in each track, passes the YOLO box to SAM (ViT-H) as a prompt and saves an overlay image and a boolean mask. | `segmented_frames/` (763 jpg), `segmented_masks/` (763 npy) |

### 1. YOLO detection

- **Model:** YOLOv8n trained from scratch (`yolov8n.yaml`)
- **Classes:** `0: droplet`, `1: falling-droplet`
- **Training:** 500 epochs, image size 640, batch 16, AdamW optimizer, lr0 = 0.001, patience 100
- **Data:** 34 annotated frames in `yolo/images/train` with labels in `yolo/labels/train`. Config file: `yolo/config.yaml`.
- **Inference output:** one `.txt` per frame in `bounding_boxes/`, one detection per line:
  ```
  class_id class_name confidence x1 y1 x2 y2
  ```

### 2. Tracking

`falling_droplet_tracks.csv` has one row per falling droplet. Key columns:

| Column | Meaning |
|---|---|
| `start_frame`, `end_frame`, `span_frames` | Frames covered by the track |
| `avg_x`, `x_drift_px` | Mean horizontal position, and how far it drifts |
| `y_start_px`, `y_end_px`, `fall_px` | Vertical travel |
| `avg_w_px`, `avg_h_px`, `h_max_px`, `h_growth` | Size and elongation as the droplet detaches |
| `d_eq_px`, `aspect_ratio` | Equivalent diameter and shape |
| `v_px_per_frame` | Fall velocity |

All values are in pixels. `FPS` and `PX_PER_MM` in the notebook are left unset, so nothing is converted to physical units yet.

### 3. Segmentation

- **Model:** SAM ViT-H (`sam_vit_h_4b8939.pth`). It isn't included here; download it from the [Segment Anything repo](https://github.com/facebookresearch/segment-anything#model-checkpoints).
- **Prompt:** the YOLO falling-droplet box in each frame of a track
- **Output names:** `Range_<track>_frame_<frame>.jpg` (overlay) and `.npy` (boolean mask, used to measure area)

## YOLO training curves

![YOLO training curves](detect/train/results.png)

The losses settle after about 100 epochs, and precision, recall and mAP level off after about 250.

| Metric | Best (epoch 489) | Final (epoch 500) |
|---|---|---|
| Precision | 0.941 | 0.937 |
| Recall | 0.947 | 0.953 |
| mAP@50 | 0.969 | 0.968 |
| mAP@50–95 | 0.754 | 0.732 |

**Note:** `yolo/config.yaml` uses the same image set for both `train` and `val`. These metrics therefore measure how well the model fits its own training data, not how well it generalises. Validating on a separate set of frames would give a fair accuracy figure.

| Precision–Recall | F1–Confidence | Confusion matrix |
|---|---|---|
| ![PR curve](detect/train/BoxPR_curve.png) | ![F1 curve](detect/train/BoxF1_curve.png) | ![Confusion matrix](detect/train/confusion_matrix_normalized.png) |

Example validation batch, with ground-truth labels on the left and predictions on the right:

| Labels | Predictions |
|---|---|
| ![val labels](detect/train/val_batch0_labels.jpg) | ![val predictions](detect/train/val_batch0_pred.jpg) |

## Folder layout

```
CU_LIS_Dataset/
├── Yolo_Cu_LIS.ipynb          # step 1: train + inference
├── Tracks_Cu_LIS.ipynb        # step 2: track falling droplets
├── track_kalman.ipynb         # step 2b: Kalman-filter tracker
├── Segment_Cu_LIS.ipynb       # step 3: SAM segmentation
├── all_frames/                # raw video frames (frame_<n>.jpg)
├── yolo/                      # training images, labels, config.yaml
├── detect/                    # YOLO training runs (curves, weights/best.pt)
├── bounding_boxes/            # YOLO detections per frame (.txt)
├── yolo_frames/               # frames with YOLO boxes drawn on
├── segmented_frames/          # SAM overlays for falling droplets
├── segmented_masks/           # SAM masks (.npy)
├── falling_droplet_tracks.csv # one row per falling droplet
├── falling_ranges.csv         # Kalman tracker ranges
└── track_detections.csv       # Kalman tracker per-box detections
```

The source video and the `.zip` archives are not in the repo because of GitHub's size limits.

## Requirements

```bash
pip install ultralytics segment_anything opencv-python torch numpy pandas matplotlib
```

The notebooks use absolute paths in their `CONFIG` cells. Change them to match your machine before you run anything.