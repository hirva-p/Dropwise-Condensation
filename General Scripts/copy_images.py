import os
import shutil

def copy_nth_images_sorted(input_folder, output_folder, interval):
    """
    Sorts images by file name, then copies every nth image from the input folder to the output folder.

    Args:
        input_folder (str): Path to the folder containing input images.
        output_folder (str): Path to save the selected images.
        interval (int): Interval at which to copy images (e.g., every 3rd image).
    """
    # Create the output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)

    # List all image files in the input folder
    image_files = [f for f in os.listdir(input_folder) if f.lower().endswith(('jpg'))]
    
    # Sort files lexicographically (default behavior of sort())
    image_files.sort()

    # If file names have numbers, use numerical sort
    try:
        image_files.sort(key=lambda x: int(''.join(filter(str.isdigit, x))))
    except ValueError:
        print("Non-numeric file names detected. Using lexicographic sort.")

    # Iterate and copy every nth image
    for i, file_name in enumerate(image_files):
        if i % interval == 0:  # Copy images at the specified interval
            input_path = os.path.join(input_folder, file_name)
            output_path = os.path.join(output_folder, file_name)
            try:
                shutil.move(input_path, output_path)
                print(f"Copied: {input_path} to {output_path}")
            except Exception as e:
                print(f"Failed to copy {file_name}: {e}")

# Example usage
input_folder = "test_dataset_frames/test2"
output_folder = "data-2/images/train"
interval = 5  # Change this to copy every nth image
copy_nth_images_sorted(input_folder, output_folder, interval)
