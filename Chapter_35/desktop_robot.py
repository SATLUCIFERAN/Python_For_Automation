
import speech_recognition as sr
import pyttsx3
import time

# --- CONFIGURATION ---
# IMPORTANT: Use the index of your microphone found in the previous test (likely 1).
MICROPHONE_INDEX = 1 

def speak(text):   
    engine = pyttsx3.init()    
    voices = engine.getProperty('voices')
    if voices:        
        engine.setProperty('voice', voices[0].id) 
    engine.setProperty('rate', 160)     
    print(f"\n[BOT RESPONSE] {text}")
    engine.say(text)   
    engine.runAndWait()    
    time.sleep(0.5) 

def run_desktop_robot(device_index):    
    r = sr.Recognizer()
    r.energy_threshold = 350
    r.pause_threshold = 0.8 

    # 2. Use Microphone as Source and Calibrate

    with sr.Microphone(device_index=device_index) as source:       
        speak("Initializing... Calibrating background noise now.")
        r.adjust_for_ambient_noise(source, duration=1.5)
        speak("Calibration complete. I am ready to receive your commands.")
        
        # 3. Continuous Listening Loop

        while True:
            try:
                print("\n[READY] Listening for command...")                
                audio = r.listen(source)               
                print("[PROCESSING] Analyzing speech...")               
                command_text = r.recognize_google(audio)
                
                # 4. Command Handling and Response (The Conversation Loop)

                if command_text:
                    print(f"[YOU] Said: \"{command_text}\"")                    
                    response = f"I heard you say, {command_text}."                   
                    speak(response)
                
            except sr.UnknownValueError:                
                speak("I'm sorry, I couldn't understand that." 
                      "Could you please repeat yourself?")                
            except sr.RequestError:                
                speak("I cannot reach the transcription service. " \
                      "Please check your internet connection.")
                time.sleep(3) 

if __name__ == '__main__':
    try:
        run_desktop_robot(MICROPHONE_INDEX)
    except Exception as e:
        print(f"A fatal error occurred during initialization: {e}")
        print("Please verify your microphone index and PyAudio installation.")
