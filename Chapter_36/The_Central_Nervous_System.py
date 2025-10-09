
import speech_recognition as sr
import pyttsx3
import time
import webbrowser 
from datetime import datetime 

# --- CONFIGURATION ---
# IMPORTANT: Use the index of your microphone found in the previous test (likely 1).
MICROPHONE_INDEX = 1 

def speak(text):
    """Initializes the TTS engine and speaks the provided text aloud."""
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    if voices:
        engine.setProperty('voice', voices[0].id) 
    engine.setProperty('rate', 160)
    
    print(f"\n[BOT RESPONSE] {text}")
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.5) 

def handle_command(command_text):
    # 1. Pre-Processing 
    command_text = command_text.lower()    
    if "open website" in command_text or "go to website" in command_text:
        website_name = command_text.replace("open website", "")\
                                   .replace("go to website", "").strip()        
    # 2.The Robust Website Opener     
        if website_name:            
            if '.' not in website_name:
                website_name = f"{website_name}.com"            
            if not (website_name.startswith("http://") or 
                    website_name.startswith("https://")):
                url = f"https://{website_name}"
            else:
                url = website_name
            webbrowser.open(url)
            return f"Opening the website {website_name} now."
        else:
            return "Please tell me the name of the website you want to open, " \
                   "like google dot com."
            
    # 3. Search Command    
    elif "search for" in command_text:
        query = command_text.replace("search for", "").strip()
        
        if query:
            url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(url)
            return f"Opening Google search for {query} now."
        else:
            return "Please specify what you would like me to search for."
            
    # 4. Time Command    
    elif "what time is it" in command_text or "tell me the time" in command_text:
        now = datetime.now()
        current_time = now.strftime("%I:%M %p") 
        return f"The current time is {current_time}."

    # 5. Exit Command

    elif "exit assistant" in command_text or "shut down" in command_text:
        speak("Goodbye! Shutting down now.")
        raise SystemExit   
    #6: Default Command (The Failsafe)
    else:
        return f"I heard you say: {command_text}. That command is not yet implemented."


def run_desktop_robot(device_index):
    # This function remains unchanged as only the command handling logic was updated.
    r = sr.Recognizer()
    r.energy_threshold = 350
    r.pause_threshold = 0.8 

    with sr.Microphone(device_index=device_index) as source:
        speak("Initializing... Calibrating background noise now.")
        r.adjust_for_ambient_noise(source, duration=1.5)
        speak("Calibration complete. I am ready to receive your commands.")
        
        while True:
            try:
                print("\n[READY] Listening for command...")
                audio = r.listen(source) 
                print("[PROCESSING] Analyzing speech...")
                command_text = r.recognize_google(audio)
                
                if command_text:
                    print(f"[YOU] Said: \"{command_text}\"")
                    response_text = handle_command(command_text)
                    speak(response_text)
                
            except sr.UnknownValueError:
                speak("I'm sorry, I couldn't understand that. Could you please repeat yourself?")
            except sr.RequestError:
                speak("I cannot reach the transcription service. Please check your internet connection.")
                time.sleep(3) 
            except SystemExit:
                return
            except Exception as e:
                print(f"[FATAL ERROR] {e}")
                speak("An unexpected error occurred while processing your command.")
                time.sleep(1)


if __name__ == '__main__':
    print("--- The Intelligent Desktop Robot Initialized ---")
    try:
        run_desktop_robot(MICROPHONE_INDEX)
    except Exception as e:
        print(f"A fatal error occurred during initialization: {e}")
        print("Please verify your microphone index and PyAudio installation.")
