import cv2
import os

# Define paths
frames_folder = "Dropwise-Condensation/Validation Dataset/YOLO Frames"  # Change to your actual frames directory
output_video_path = "Dropwise-Condensation/Validation Dataset/output_video.mp4"

# Get sorted list of frame filenames
frame_files = sorted(os.listdir(frames_folder))  # Ensures correct frame order

# Read the first frame to get width & height
first_frame = cv2.imread(os.path.join(frames_folder, frame_files[0]))
height, width, layers = first_frame.shape

# Define video writer (MP4 format, 30 FPS)
fps = 30  # Change FPS if needed
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
video = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

# Process and write each frame
for frame_file in frame_files:
    frame_path = os.path.join(frames_folder, frame_file)
    frame = cv2.imread(frame_path)
    
    if frame is not None:
        video.write(frame)
        print(f"Added: {frame_file}")
    else:
        print(f"Skipped: {frame_file} (Couldn't read)")

# Release video writer
video.release()
print(f"Video saved at: {output_video_path}")
