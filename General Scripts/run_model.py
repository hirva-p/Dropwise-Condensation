from ultralytics import YOLO
import cv2
import os

# Load the trained YOLO model
model = YOLO("Dropwise-Condensation/Validation Dataset/train 500 epochs/weights/best.pt")  # Update the path if necessary
input_frames_folder = "Dropwise-Condensation/Validation Dataset/All Frames"
output_frames_folder = "Dropwise-Condensation/Validation Dataset/YOLO Frames"

# Ensure output folder exists
os.makedirs(output_frames_folder, exist_ok=True)

# Process each frame
for frame_name in sorted(os.listdir(input_frames_folder)):  # Ensure sorted order if required
    frame_path = os.path.join(input_frames_folder, frame_name)
    
    # Read the frame
    frame = cv2.imread(frame_path)
    
    # Run YOLO on the frame
    results = model(frame)
    
    # Get annotated image with bounding boxes
    for result in results:
        annotated_frame = result.plot()  # Draw bounding boxes on the frame
    
    # Save the output frame
    output_path = os.path.join(output_frames_folder, frame_name)
    cv2.imwrite(output_path, annotated_frame)
    print(f"Processed and saved: {output_path}")
