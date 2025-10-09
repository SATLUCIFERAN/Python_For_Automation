import speech_recognition as sr
import time

# --- CONFIGURATION ---
# IMPORTANT: Replace 1 with the index number of your microphone found in the previous test.
MICROPHONE_INDEX = 1 

def listen_for_command(device_index):
    """
    Initializes the Recognizer, listens for a voice command, 
    and uses the Google Speech API to convert the audio to text.
    Returns the transcribed text or None on failure.
    """
    # 1. Initialize Recognizer Object (The Brain)
    r = sr.Recognizer()

    # Set parameters for better noise handling
    r.energy_threshold = 350
    r.pause_threshold = 1.2

    # 2. Use Microphone as Source (The Ears)
    with sr.Microphone(device_index=device_index) as source:
        print("Bot is calibrating background noise, please wait...")
        
        # Adjust for ambient noise for 1 second to dynamically set the silence level.
        r.adjust_for_ambient_noise(source, duration=1.0)
        
        print("Calibration complete. Listening started...")
        
        # 3. Create Continuous Listening Loop
        while True:
            try:
                # Prompt before listening starts
                print("\n[READY] Say a command now...")
                
                # Listen to the Source - This line pauses the script until speech is detected.
                audio = r.listen(source) 
                
                print("[PROCESSING] Analyzing speech...")
                
                # Transcribe Audio using Google API
                command_text = r.recognize_google(audio)
                
                print(f"[SUCCESS] You said: \"{command_text}\"")
                # In a real app, you would pass command_text to a command handler function here.
                
            except sr.UnknownValueError:
                print("[IDLE] Sorry, I did not catch that command. Trying again...")
                # Continue loop to listen again
                time.sleep(0.5) 
            except sr.RequestError:
                print("[ERROR] Could not connect to the Google Speech Recognition service. Check network.")
                # Wait a bit before retrying the connection attempt
                time.sleep(3) 

if __name__ == '__main__':
    print("--- Continuous Voice Listener Initialized ---")
    listen_for_command(MICROPHONE_INDEX)
