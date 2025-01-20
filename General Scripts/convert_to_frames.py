import cv2
import os

def save_frames_from_mp4(video_path, output_folder, frame_interval=1):
    """
    Extracts and saves frames from an MP4 video file.

    Parameters:
    - video_path (str): Path to the MP4 video file.
    - output_folder (str): Directory to save the extracted frames.
    - frame_interval (int): Interval between frames to be saved (default is 1, meaning save every frame).
    """
    # Check if the output folder exists; create if not
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Load the video
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Could not open video.")
        return

    frame_count = 0
    saved_count = 0

    while True:
        ret, frame = cap.read()

        if not ret:  # End of the video
            break

        # Save every nth frame
        if frame_count % frame_interval == 0:
            output_path = os.path.join(output_folder, f"frame_t17_{saved_count:04d}.jpg")
            cv2.imwrite(output_path, frame)
            saved_count += 1

        frame_count += 1

    # Release the video capture object
    cap.release()
    print(f"Frames saved: {saved_count}")

# Example usage
video_path = "../t17.mp4"  # Replace with your video file path
output_folder = "test_dataset_frames/mixed"  # Replace with your desired output folder
frame_interval = 1  # Save every 30th frame (adjust as needed)

save_frames_from_mp4(video_path, output_folder, frame_interval)
