import speech_recognition as sr
import pyttsx3
import time
import webbrowser
from datetime import datetime
from textblob import TextBlob  # Our Natural Language Processor!

# --- CONFIGURATION ---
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

def analyze_tags(text):
    """
    Tags the command text and applies the critical developer patch.
    This function processes text into structured grammatical data.
    """
    blob = TextBlob(text)
    tags = list(blob.tags)

    # Patch: Fix 'open' mis-tagged as JJ when followed by a noun
    if tags and tags[0][0].lower() == "open" and tags[0][1] == "JJ":
        if len(tags) > 1 and tags[1][1].startswith("NN"):
            tags[0] = (tags[0][0], "VB")  # keep original casing

    return tags

def handle_command(command_text):
    """
    NLP-ENABLED DECISION-MAKER built on TextBlob tags.
    Includes minimal patches for robustness.
    """
    original_text = command_text              # keep for tagging
    low = command_text.lower()                # use for splitting/cleanup
    tags = analyze_tags(original_text)        # tag original text

    intent = None
    trigger_word = None

    filler_verbs = {'please'}  # minimal polite filter

    # helper to peek the next token
    def next_token(i):
        return tags[i+1][0].lower() if i + 1 < len(tags) else ""

    # Step 1: Identify the main intent (Verb)
    for i, (word, tag) in enumerate(tags):
        wlow = word.lower()

        # --- Tiny Patch A (tweak): treat "launch" mis-tagged as NN/JJ as a verb (any position)
        if wlow == "launch" and tag in {"NN", "JJ"}:
            tag = "VB"

        # --- Tiny Patch B: detect phrasal verb "shut down"
        if wlow == "shut" and next_token(i) == "down":
            trigger_word = "shut"
            intent = "exit"
            break

        # Only verbs (VB*) drive intent; modals (MD) and others are skipped
        if not tag.startswith('VB'):
            if tag == "MD":  # can, would, etc.
                continue
            # optionally skip polite preamble "would like ..."
            if wlow == "would" and next_token(i) == "like":
                continue
            continue

        # filter polite marker if it ever comes in as a VB
        if wlow in filler_verbs:
            continue

        trigger_word = wlow

        if wlow in ['open', 'go', 'launch', 'browse', 'visit']:
            intent = 'open_site'
        elif wlow in ['search', 'look', 'find']:
            intent = 'search'
        elif wlow in ['tell', 'check', 'give']:
            if 'time' in low or 'hour' in low:
                intent = 'time'
        elif wlow in ['exit', 'shutdown', 'close', 'terminate', 'quit']:
            intent = 'exit'

        if intent:
            break

    # --- Step 2: Execute Command Based on Intent ---
    if not intent:
        return f"I analyzed your command, but I couldn't determine the core action. I heard: {low}"

    if intent == 'search':
        query = low.split(trigger_word, 1)[-1].strip()
        tokens = query.split()
        tokens = [t for t in tokens if t not in {'for', 'up', 'please'}]
        query = " ".join(tokens).strip()
        if query:
            url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(url)
            return f"Opening Google search for {query} now."
        else:
            return "You asked me to search, but you didn't specify what for."

    elif intent == 'open_site':
        site = low.split(trigger_word, 1)[-1].strip()
        for phrase in ["website", "the", "for me now", "for me", "now", "please"]:
            site = site.replace(phrase, " ")
        site = " ".join(site.split())
        if site:
            if '.' not in site:
                site = f"{site.split()[0]}.com"
            url = site if site.startswith("http") else f"https://{site}"
            webbrowser.open(url)
            return f"Opening the website {site} now."
        else:
            return "Please tell me the name of the website you want to open."

    elif intent == 'time':
        now = datetime.now()
        current_time = now.strftime("%I:%M %p")
        return f"The current time is {current_time}."

    elif intent == 'exit':
        speak("Goodbye! Shutting down now.")
        raise SystemExit

    return f"I successfully identified the intent to '{intent}', but the target was unclear."

def run_desktop_robot(device_index):
    """Loop manager calling the refactored handle_command."""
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
    print("--- The NLP-Enabled Desktop Robot Initialized ---")
    try:
        run_desktop_robot(MICROPHONE_INDEX)
    except Exception as e:
        print(f"A fatal error occurred during initialization: {e}")
        print("Please verify your microphone index and PyAudio installation.")
