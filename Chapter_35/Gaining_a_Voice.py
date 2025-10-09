
import pyttsx3
import time

def speak(text):
    """
    Initializes the TTS engine, sets voice properties, 
    and speaks the provided text aloud.
    """
    # 1. Initialize the Engine
    engine = pyttsx3.init()
    
    # 2. Configure Voice Properties
    # Get a list of available voices. 
    # Use voices[0] or voices[1] to try different genders/accents.
    voices = engine.getProperty('voices')
    
    # We choose the first available voice for simplicity (often a male or female default)
    if voices:
        engine.setProperty('voice', voices[0].id) 
        
    # Adjust the speaking rate (words per minute). 150-170 WPM is natural.
    engine.setProperty('rate', 160)
    
    # 3. Speak the Text
    print(f"[BOT] Speaking: \"{text}\"")
    engine.say(text)
    
    # 4. Wait for Speech to Finish
    # This crucial line blocks the script until the speaking is 100% complete.
    engine.runAndWait()
    
    # Optional: A small pause after speaking
    time.sleep(0.5) 

if __name__ == '__main__':
    print("--- TTS Engine Test Initialized ---")
    
    # Test 1: Simple confirmation
    speak("Hello, I am your new desktop voice assistant. Testing complete.")
    
    # Test 2: Confirmation with a personalized rate
    speak("I am ready to listen for your next command.")
    
    print("--- TTS Test Complete ---")
