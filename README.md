# Dropwise Condensation: Falling-Droplet Detection and Measurement

This project measures **droplet departure in dropwise condensation** from video of condensing tubes. A computer-vision pipeline finds every droplet on the tube and picks out the ones that fall off. It then tracks each falling droplet through the frames and segments its exact shape, so its size, shape and fall velocity can be measured.

![Segmented falling droplet](CU_LIS_Dataset/segmented_frames/Range_6_frame_70750.jpg)

*A falling droplet found by YOLO (red box) and segmented by SAM (green mask), from the CU_LIS dataset.*

## Pipeline

Each dataset is processed in the same four steps:

```
 Video ──► Frames ──► YOLOv8 detection ──► Tracking ──► SAM segmentation ──► Measurements
          (.jpg)     droplet /            link boxes    exact droplet         size, shape,
                     falling-droplet      into falls    masks (.npy)          velocity (.csv)
```

| Step | Tool | Output |
|---|---|---|
| 1. Frame extraction | OpenCV (`General Scripts/convert_to_frames.py`) | One `.jpg` per video frame |
| 2. Detection | YOLOv8n, 2 classes: `droplet`, `falling-droplet` | One `.txt` of boxes per frame |
| 3. Tracking | Box linking by horizontal position, plus a Kalman-filter alternative | One row per falling droplet (`falling_droplet_tracks.csv`) |
| 4. Segmentation | Segment Anything (ViT-H), prompted with the YOLO box | Overlay images and boolean masks |

## Worked example: CU_LIS

[`CU_LIS_Dataset/`](CU_LIS_Dataset/) is the complete reference run of the pipeline. Its notebooks run in this order:

1. **`Yolo_Cu_LIS.ipynb`**: trains YOLOv8n and runs detection on all 3,423 frames
2. **`Tracks_Cu_LIS.ipynb`**: links detections into **134 falling-droplet tracks**
3. **`Segment_Cu_LIS.ipynb`**: SAM segmentation, giving **763 segmented frames**

**YOLO training** (`detect/train-3`: 500 epochs, AdamW, lr0 = 0.001, image size 640):

![YOLO training curves](CU_LIS_Dataset/detect/train-3/results.png)

| Precision | Recall | mAP@50 | mAP@50–95 |
|---|---|---|---|
| 0.941 | 0.947 | 0.969 | 0.754 |

*Best epoch (489). These are measured on the training images, because the config uses the same set for training and validation.*

**Tracking output.** Each row of `falling_droplet_tracks.csv` describes one falling droplet: start and end frames, fall distance, equivalent diameter, aspect ratio and velocity, all in pixels.

Read [`CU_LIS_Dataset/README.md`](CU_LIS_Dataset/README.md) for more information.

## Repository layout

| Folder | Contents |
|---|---|
| [`CU_LIS_Dataset/`](CU_LIS_Dataset/) | Copper / LIS. Full pipeline, and the reference example above. |
| [`Al_Dataset/`](Al_Dataset/) | Aluminium. YOLO, tracking and segmentation notebooks (`*_AL.ipynb`), plus droplet area and attachment CSVs. |
| [`SS_Dataset/`](SS_Dataset/) | Stainless Steel. `pipeline.ipynb`, annotations, YOLO runs and segmented frames. |
| [`Validation Dataset/`](Validation Dataset/) | Validation recording. YOLO model trained for 500 epochs, bounding boxes, `segment.ipynb`, `Final_calc.csv`. |
| [`Old Dataset /`](Old%20Dataset%20/) | First experiments: background subtraction, early YOLO model, `segment.py`. |
| [`General Scripts/`](General%20Scripts/) | Shared helper scripts (see below). |
| `Combine.ipynb`, `dropwise.ipynb` | Older Notebooks that use older versions of pipelines. |

### General scripts

| Script | Purpose |
|---|---|
| `convert_to_frames.py` | Split a video into `.jpg` frames |
| `copy_images.py` | Copy every *n*th frame, for picking frames to annotate |
| `crop_images.py` | Crop every frame to the same region |
| `model.py` | Train YOLOv8n from `config.yaml` |
| `run_model.py` | Run a trained YOLO model over a folder of frames and save boxes |
| `make_video.py` | Join annotated frames back into a video |

## Data not included

GitHub limits file and repository sizes, so these are **not** in the repo:

- Source videos (`.mp4`)
- Zip archives (`.zip`)
- The SAM checkpoint `sam_vit_h_4b8939.pth`. Download it from the [Segment Anything repo](https://github.com/facebookresearch/segment-anything#model-checkpoints).

## Setup

```bash
pip install ultralytics segment_anything opencv-python torch numpy pandas matplotlib pillow
```

The notebooks and scripts use absolute paths in their `CONFIG` sections. Change them to your own paths before you run anything.
