
from PIL import Image

# Open an image file.
try:
    img = Image.open('my_photo.png')
    
    print(f"Original size of the image: {img.size}")

    # Define the new size.
    new_size = (500, 500)

    # Resize the image.
    resized_img = img.resize(new_size)

    # Save the resized image with a new name.
    resized_img.save('resized_photo.png')
    
    print(f"New size of the image: {resized_img.size}")
    print("Resized image saved as 'resized_photo.png'.")

except FileNotFoundError:
    print("Error: The file 'my_photo.png' was not found.")