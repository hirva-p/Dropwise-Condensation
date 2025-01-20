import os
from PIL import Image

def crop_images(input_folder, output_folder, crop_box):
    """
    Crops all images in a folder to the same region and saves them to another folder.

    Args:
        input_folder (str): Path to the folder containing input images.
        output_folder (str): Path to save the cropped images.
        crop_box (tuple): The crop rectangle, as (left, upper, right, lower).
    """
    # Create the output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)

    # Iterate through all files in the input folder
    for file_name in os.listdir(input_folder):
        input_path = os.path.join(input_folder, file_name)

        # Ensure the file is an image
        if os.path.isfile(input_path) and file_name.lower().endswith(('png', 'jpg', 'jpeg')):
            try:
                # Open the image
                with Image.open(input_path) as img:
                    # Crop the image using the specified crop box
                    cropped_img = img.crop(crop_box)
                    
                    # Save the cropped image to the output folder
                    output_path = os.path.join(output_folder, file_name)
                    cropped_img.save(output_path)
                    print(f"Cropped and saved: {output_path}")
            except Exception as e:
                print(f"Failed to process {file_name}: {e}")

# Example usage
input_folder = "test_dataset_frames/final/test"
output_folder = "test_dataset_frames/cropped/test"

# Define the crop box (e.g., top-left corner: (left, upper, right, lower))
crop_box = (1370, 170, 1750, 300)  # Adjust as per your requirement
crop_images(input_folder, output_folder, crop_box)
