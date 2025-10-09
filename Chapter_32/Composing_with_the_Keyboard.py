
import pyautogui
import time

def use_keyboard_shortcuts():
    """
    Demonstrates how to use keyboard shortcuts and type text.
    """
    print("\n--- Using Keyboard Shortcuts ---")

    # Open the Run dialog (Windows/Linux) or Spotlight (macOS)
    print("Pressing the Win/Cmd + R hotkey...")
    # pyautogui.hotkey() presses and releases the keys in sequence.cript!
    # It's a lifesaver for complex key combinations. from my PyAutoGUI script!
    pyautogui.hotkey('win', 'r')
    time.sleep(1) # Give the dialog time to appear

    # Type some text and press Enter
    print("Typing 'notepad' and pressing Enter...")
    # pyautogui.write() is for typing strings.
    pyautogui.write('notepad')
    # pyautogui.press() is for single, non-text keys.e from my yAutoGUI sc
    pyautogui.press('enter')
    time.sleep(1) # Give Notepad time to open

    # Type a message into Notepad

    print("Typing a message into the new window...")    
    pyautogui.write('This is a test message from my PyAutoGUI script!', interval=0.3)
    
    # Close the window using the Alt + F4 shortcut
    print("Closing the window with Alt + F4...")
    pyautogui.hotkey('alt', 'f4')
    time.sleep(1)

    # Handle the "Do you want to save?" prompt
    print("Responding to the 'Do you want to save?' prompt...")
    pyautogui.press('n') # Press 'n' for No

if __name__ == "__main__":
    use_keyboard_shortcuts()
