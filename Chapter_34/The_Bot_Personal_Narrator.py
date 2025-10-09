
import os
from gtts import gTTS

def generate_voice_alert(text_to_speak, filename="alert.mp3", language='en'):
    """
    Converts a string of text into a spoken audio file (.mp3) using gTTS.
    
    This function gives the bot a voice for alerts, mission updates, or video narration.
    
    Args:
        text_to_speak (str): The text the bot should read aloud.
        filename (str): The name of the output audio file.
        language (str): The language code (e.g., 'en', 'es', 'fr').
    """
    print("--- Starting Text-to-Speech Ritual ---")
    
    # Check for empty text input
    if not text_to_speak:
        print("Error: No text provided for speech synthesis.")
        return

    # 1. The Synthesis Ritual: Create the gTTS object
    try:
        print(f"Action: Synthesizing text into {language} dialect...")
        
        # 'slow=False' ensures the speech sounds natural, not robotic
        tts = gTTS(text=text_to_speak, lang=language, slow=False)
        
        # 2. The Final Render: Save the audio data to a file
        tts.save(filename)
        
        print(f"Success: Cinematic audio asset saved as '{filename}'.")
        
    except Exception as e:
        print(f"Synthesis Error: Could not generate audio file. Ensure network access. Details: {e}")
        return

if __name__ == "__main__":
    # The new, cinematic text the bot will speak (Inspired by The Matrix)
    alert_message = "Protocol confirmed. The core has loaded. Welcome to the real world."
    
    # Generate the crucial 'alert.mp3' file for use in the next sections
    generate_voice_alert(alert_message)
    
    # Optional: Generate a French confirmation for multi-language projects
    # generate_voice_alert("Protocole confirmé. Le cœur a chargé.", "french_alert.mp3", 'fr')
