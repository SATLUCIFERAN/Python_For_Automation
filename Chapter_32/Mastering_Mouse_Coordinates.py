
import pyautogui


def master_coordinates():

    print("--- Mastering Mouse Coordinates ---")   
    screen_width, screen_height = pyautogui.size()
    print(f"Your screen resolution is: {screen_width}x{screen_height}")  

    print("Moving the mouse to the center of the screen...")   
    pyautogui.moveTo(screen_width / 2, screen_height / 2, duration=2)    
    current_x, current_y = pyautogui.position()
    print(f"Current mouse position: X={current_x}, Y={current_y}")
    
    print("Moving the mouse down 50 pixels from its current position...")    
    pyautogui.move(0, 50, duration=1)   
    print("Clicking at position (100, 100)...")
    pyautogui.click(100, 100)

if __name__ == "__main__":
    master_coordinates()


