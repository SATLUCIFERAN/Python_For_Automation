import pyautogui
import time
import os

# Set a pause between actions to allow the browser to load and react
pyautogui.PAUSE = 1.5

# Define the search subjects (Apollo 11 Crew)
SEARCH_SUBJECTS = ["Neil Armstrong", "Buzz Aldrin", "Michael Collins"]
SCREENSHOT_DIR = "research_captures"

def automated_research_bot():
    """
    Launches a browser, searches for subjects, scrolls, and captures targeted screenshots with high precision.
    The ratios are now maximized to capture the full text column without clipping.
    """
    print("--- Starting Automated Research Bot (Apollo Precision) ---")
    
    # 1. Setup the environment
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

    # 3. Automation Loop: Search, Scroll, and Capture
    for subject in SEARCH_SUBJECTS:
        print(f"\nProcessing subject: {subject}")
        
        # Select the address bar and search
        pyautogui.hotkey('alt', 'd') 
        pyautogui.write(f"google.com/search?q={subject} biography")
        pyautogui.press('enter')
        time.sleep(5) 

        # --- CAPTURE 1: KNOWLEDGE PANEL REGION (Right Side) ---
        # Focuses on the right-hand information box.
        left_start_kp = int(screen_width * 0.60)
        top_start_kp = int(screen_height * 0.28) # Start below the search bar
        capture_width_kp = int(screen_width * 0.35)
        capture_height_kp = int(screen_height * 0.40) 

        INFO_BOX_REGION = (left_start_kp, top_start_kp, capture_width_kp, capture_height_kp) 

        # Take the initial targeted screenshot
        filename = f"{subject.replace(' ', '_')}_info.png"
        screenshot_path = os.path.join(SCREENSHOT_DIR, filename)
        pyautogui.screenshot(screenshot_path, region=INFO_BOX_REGION)
        print(f"Captured knowledge panel for {subject}.")
        
        # Scroll command to reveal more page content
        print("Scrolling down to capture main content...")
        pyautogui.scroll(-700) 
        time.sleep(3) # Increased pause to allow page content to settle
        
        # --- CAPTURE 2: LOWER CONTENT REGION (Left Side) ---
        # Maximum height and raised starting point to eliminate all clipping.
        left_start_art = int(screen_width * 0.05)
        top_start_art = int(screen_height * 0.25) # Raised start point for better top coverage
        capture_width_art = int(screen_width * 0.5) 
        capture_height_art = int(screen_height * 0.80) # Near-maximized height

        LOWER_PAGE_REGION = (left_start_art, top_start_art, capture_width_art, capture_height_art) 
        filename_lower = f"{subject.replace(' ', '_')}_lower.png"
        screenshot_path_lower = os.path.join(SCREENSHOT_DIR, filename_lower)
        pyautogui.screenshot(screenshot_path_lower, region=LOWER_PAGE_REGION)
        print(f"Captured **MAXIMIZED** lower page section for {subject}.")
        
    # 4. Clean up
    print("\nClosing browser...")
    pyautogui.hotkey('alt', 'f4')
    print("Research bot task complete! Check the 'research_captures' folder.")

if __name__ == "__main__":
    try:
        automated_research_bot()
    except Exception as e:
        print(f"An error occurred: {e}")
