
import pyautogui
import time
import os


pyautogui.PAUSE = 1.5
SEARCH_SUBJECTS = ["Neil Armstrong", "Buzz Aldrin", "Michael Collins"]
SCREENSHOT_DIR = "research_captures"

def automated_research_bot():   
    print("--- Starting Automated Research Bot (Targeted Content Capture) ---")
    
    
    if not os.path.exists(SCREENSHOT_DIR):
        os.makedirs(SCREENSHOT_DIR)
        print(f"Created directory: {SCREENSHOT_DIR}")
    
    screen_width, screen_height = pyautogui.size()
    print(f"Screen Resolution: {screen_width}x{screen_height}")

    # 2. Launch the Web Browser
    print("Launching browser via Run command...")
    pyautogui.hotkey('win', 'r') 
    time.sleep(1)
    pyautogui.write('chrome')
    pyautogui.press('enter')
    time.sleep(4) 
    
    # CRITICAL STEP: Maximize the Window for predictable screen dimensions
    print("Maximizing browser window...")
    pyautogui.hotkey('win', 'up') 
    time.sleep(1) 

    # --- Define the Content-Only Region ---
    # Assuming a maximized browser window:
    # Top content starts ~120 pixels down (below tabs/address bar).
    # Content height ends ~50 pixels up (above the Windows taskbar/bottom browser bar).
    # These pixels are absolute, not ratios, for maximum stability on a maximized window.
    TOP_OFFSET = 120
    BOTTOM_OFFSET = 50
    
    CONTENT_REGION = (
        0,                                   # X: Start at far left
        TOP_OFFSET,                          # Y: Start below browser address bar
        screen_width,                        # Width: Full width of screen
        screen_height - TOP_OFFSET - BOTTOM_OFFSET # Height: Calculates height between offsets
    )

    # 3. Automation Loop: Search, Scroll, and Capture
    for subject in SEARCH_SUBJECTS:
        print(f"\nProcessing subject: {subject}")
        
        # Select the address bar and search
        pyautogui.hotkey('alt', 'd') 
        pyautogui.write(f"google.com/search?q={subject} biography")
        pyautogui.press('enter')
        time.sleep(5) 

        # --- CAPTURE 1: TARGETED CONTENT (TOP) ---
        # Captures only the webpage content area of the maximized window.
        filename_top = f"{subject.replace(' ', '_')}_content_top.png"
        screenshot_path_top = os.path.join(SCREENSHOT_DIR, filename_top)
        pyautogui.screenshot(screenshot_path_top, region=CONTENT_REGION) 
        print(f"Captured clean top page content for {subject}.")
        
        # Scroll command to reveal lower page content
        print("Scrolling down to capture the rest of the content...")
        # Scroll aggressively to ensure a full page turn without overlap.
        pyautogui.scroll(-2500) 
        time.sleep(3) 
        
        # --- CAPTURE 2: TARGETED CONTENT (BOTTOM) ---
        # Captures the new content revealed after the scroll, using the same clean region.
        filename_bottom = f"{subject.replace(' ', '_')}_content_bottom.png"
        screenshot_path_bottom = os.path.join(SCREENSHOT_DIR, filename_bottom)
        pyautogui.screenshot(screenshot_path_bottom, region=CONTENT_REGION) 
        print(f"Captured clean bottom page content for {subject}.")
        
    # 4. Clean up
    print("\nClosing browser...")
    pyautogui.hotkey('alt', 'f4')
    print("Research bot task complete! Check the 'research_captures' folder.")

if __name__ == "__main__":
    try:
        automated_research_bot()
    except Exception as e:
        print(f"An error occurred: {e}")
