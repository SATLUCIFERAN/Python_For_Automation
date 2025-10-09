import pytesseract
from PIL import Image

# Make sure the Tesseract executable path is set correctly for your system.
# On Windows, it might be something like:
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Open a scanned image file. Let's assume you have an image file named 'scanned_receipt.png'.
try:
    scanned_image = Image.open('dummy_scanned.png')

    # Use pytesseract to extract all the text from the image.
    extracted_text = pytesseract.image_to_string(scanned_image)

    print("--- Extracted Text ---")
    print(extracted_text)

except FileNotFoundError:
    print("Error: The file 'scanned_receipt.png' was not found.")