
import os
from PIL import Image

# Define the folders for input and output.
image_folder = 'picture'
output_folder = 'watermarked_pictures'

# Check if the output folder exists, and create it if not.
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Open the watermark image once, before the loop.
try:
    watermark = Image.open('watermark.png').convert("RGBA")
    # Resize the watermark once for efficiency.
    # We'll calculate its size relative to the first image we process.
except FileNotFoundError:
    print("Error: The file 'watermark.png' was not found.")
    exit()

print(f"Starting the watermarking process for all images in '{image_folder}'...")

# Loop through all the files in the image folder.
for filename in os.listdir(image_folder):
    # Construct the full path to the image file.
    file_path = os.path.join(image_folder, filename)

    # Check if the file is a valid image.
    if os.path.isfile(file_path) and filename.lower().endswith(('.png', '.jpg', '.jpeg')):
        try:
            # Open the main image.
            main_image = Image.open(file_path).convert('RGBA')

            # Resize the watermark to 20% of the main image's width.
            watermark_size = (int(main_image.width * 0.2), int(main_image.width * 0.2))
            resized_watermark = watermark.resize(watermark_size)
            
            # Create a transparent layer for the watermark.
            transparent = Image.new('RGBA', main_image.size, (0, 0, 0, 0))
            
            # Position the watermark in the bottom right corner.
            position = (main_image.width - watermark_size[0], main_image.height - watermark_size[1])
            transparent.paste(resized_watermark, position, mask=resized_watermark)

            # Combine the main image with the watermark layer.
            watermarked_image = Image.alpha_composite(main_image, transparent)
            
            # Define the path for the new watermarked image.
            output_path = os.path.join(output_folder, 'watermarked_' + filename)
            
            # Save the final image.
            watermarked_image.save(output_path)
            
            print(f"Successfully watermarked '{filename}' and saved to '{output_path}'.")

        except Exception as e:
            print(f"Could not process '{filename}': {e}")