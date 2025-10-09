# pip install pyautogui
# (for confidence matching) pip install opencv-python pillow

import pyautogui
import time

def find_button_and_click(button_image_path):
    """
    Commands the virtual assistant to find a button on the screen and click it.
    """
    print(f"Searching for the button at '{button_image_path}'...")
    try:
        time.sleep(0.3)  # NEW: let the UI settle a moment
        try: pyautogui.moveTo(5, 5)  # NEW: keep cursor off target to avoid occlusion
        except: pass

        # NEW: hint a search region (optional). Remove 'region=' to scan full screen.
        sw, sh = pyautogui.size()
        region_hint = (0, 0, sw, sh)  # or (0, 0, sw, sh // 2) to search top half only

        # NEW: use confidence + grayscale (requires opencv-python)
        button_location = pyautogui.locateOnScreen(
            button_image_path, confidence=0.85, grayscale=True, region=region_hint
        )

        if button_location:
            print("Button found! Now clicking...")
            button_center = pyautogui.center(button_location)
            pyautogui.click(button_center)
            print("Click successful!")
        else:
            print("Button not found. Try a tighter crop, lower confidence (e.g., 0.75), or remove region=.")
    except Exception as e:
        print(f"An error occurred: {e}")

def type_text(text_to_type, interval=0.1):
    print(f"Typing the following: '{text_to_type}'")
    pyautogui.write(text_to_type, interval=interval)
    print("Typing complete!")

if __name__ == "__main__":
    print("Beginning the PyAutoGUI demonstration...")

    button_image = r"C:\Users\ASUS\Desktop\python_book_6\Chapter_32\test_button.png"
    find_button_and_click(button_image)

    time.sleep(2)

    text = "Hello, world! This is my first robot typing for me."
    type_text(text)

    print("Demonstration complete. Your virtual assistant is ready for your commands.")
