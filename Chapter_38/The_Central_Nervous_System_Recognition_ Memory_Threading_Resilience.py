import speech_recognition as sr
import pyttsx3
import time
import webbrowser
from datetime import datetime
from textblob import TextBlob
import os  # For file operations
import schedule  # Defines recurring tasks for automation
import threading # Runs the scheduler simultaneously with the voice loop

# --- CONFIGURATION ---
MICROPHONE_INDEX = 1
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MEMORY_FILE = os.path.join(BASE_DIR, "robot_memory.txt")

# --- UTILITY FUNCTIONS (MEMORY) ---

def get_note_count():
    """Reads the total number of notes in the memory file. Used by the scheduled task."""
    try:
        if not os.path.exists(MEMORY_FILE):
            return 0
        with open(MEMORY_FILE, 'r') as f:
            return len(f.readlines())
    except Exception:
        return 0

def save_note(content):
    """Appends a new note to the memory file."""
    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        note = f"[{timestamp}] {content}\n"
        with open(MEMORY_FILE, 'a') as f:
            f.write(note)
        return f"I have successfully saved the note: '{content}'"
    except Exception as e:
        print(f"[MEMORY ERROR] Could not save note: {e}")
        return "I encountered an error while trying to save that to my memory file."

def read_notes():
    """Reads the latest three notes from the memory file."""
    try:
        if not os.path.exists(MEMORY_FILE) or os.stat(MEMORY_FILE).st_size == 0:
            return "I haven't recorded any notes yet. My memory file is empty."
        with open(MEMORY_FILE, 'r') as f:
            notes = f.readlines()
        latest_notes = notes[-3:]
        clean_notes = [note.strip().split('] ', 1)[-1] for note in latest_notes]
        if len(notes) > 3:
            summary_text = f"You have {len(notes)} total notes. The latest three are: "
        else:
            summary_text = "Here are all the notes I have recorded for you: "
        return summary_text + " \n1. " + " \n2. ".join(clean_notes)
    except Exception as e:
        print(f"[MEMORY ERROR] Could not read notes: {e}")
        return "I encountered an error while trying to access my memory file."

# --- CORE FUNCTIONS ---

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
    """Tags the command text and applies the critical developer patch."""
    blob = TextBlob(text)
    tags = list(blob.tags)

    # Patch: Fix 'open' mis-tagged as JJ when followed by a noun
    if tags and tags[0][0].lower() == "open" and tags[0][1] == "JJ":
        if len(tags) > 1 and tags[1][1].startswith("NN"):
            tags[0] = (tags[0][0], "VB")
    return tags

def handle_command(command_text):
    """
    NLP-ENABLED DECISION-MAKER built on TextBlob tags.
    """
    original_text = command_text
    low = command_text.lower()
    tags = analyze_tags(original_text)

    intent = None
    trigger_word = None

    filler_verbs = {'please'}

    # helper to peek the next token
    def next_token(i):
        return tags[i+1][0].lower() if i + 1 < len(tags) else ""

    # Step 1: Identify the main intent (Verb)
    for i, (word, tag) in enumerate(tags):
        wlow = word.lower()

        # *** Minimal tweak: treat "launch" OR "record" mis-tagged as NN/JJ as a verb
        if wlow in {"launch", "record"} and tag in {"NN", "JJ"}:
            tag = "VB"

        # detect phrasal verb "shut down"
        if wlow == "shut" and next_token(i) == "down":
            trigger_word = "shut"
            intent = "exit"
            break

        # Only verbs (VB*) drive intent; modals (MD) and others are skipped
        if not tag.startswith('VB'):
            if tag == "MD":
                continue
            if wlow == "would" and next_token(i) == "like":
                continue
            continue

        # filter polite marker if it ever comes in as a VB
        if wlow in filler_verbs:
            continue

        trigger_word = wlow

        # --- INTENT MAPPING for MEMORY ---
        if wlow in ['record', 'save', 'write', 'add']:
            intent = 'save_note'
        elif wlow in ['read', 'show', 'recall', 'get']:
            if 'note' in low or 'memory' in low:
                intent = 'read_notes'
        # --- EXISTING INTENTS ---
        elif wlow in ['open', 'go', 'launch', 'browse', 'visit']:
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

    elif intent == 'save_note':
        note_content = original_text.split(trigger_word, 1)[-1].strip()
        for phrase in ["that", "a note", "a reminder", "the fact", "to my memory"]:
            if note_content.lower().startswith(phrase):
                note_content = note_content[len(phrase):].strip()
        if note_content:
            return save_note(note_content)
        else:
            return "What exactly do you want me to record?"

    elif intent == 'read_notes':
        return read_notes()

    elif intent == 'exit':
        speak("Goodbye! Shutting down now.")
        raise SystemExit

    return f"I successfully identified the intent to '{intent}', but the target was unclear."

# --- SCHEDULER IMPLEMENTATION (NEW) ---

def scheduled_time_announcement():
    """Proactive task: Announces the current time."""
    now = datetime.now().strftime("%I:%M %p")
    print("\n[PROACTIVE TASK] Running scheduled time announcement...")
    # We use print here so as not to interrupt the user with speech too often during testing
    print(f"AUTOMATED ANNOUNCEMENT: The time is {now}")

    # TEMPORARY CRASH INJECTION for Test Validation (Will cause a division by zero error)
    x = 1 / 0 

def scheduled_memory_summary():
    """Proactive task: Announces memory summary using the memory utility."""
    count = get_note_count()
    print("\n[PROACTIVE TASK] Running scheduled memory summary...")
    if count > 0:
        speak(f"Just a quick automated memory check. You currently have {count} recorded notes in your file.")
    else:
        speak("Automated check complete. Your memory file is currently empty.")

def setup_scheduler():
    """Defines the recurring jobs for the robot."""
    print("\n--- SCHEDULER SETUP ---")
    
    # 1. Frequent Task (30 seconds for quick verification that threading works)
    schedule.every(30).seconds.do(scheduled_time_announcement)
    print("Scheduled Time Announcement every 30 seconds.")

    # 2. Less Frequent Task (Proactive check using robot features)
    schedule.every(2).minutes.do(scheduled_memory_summary)
    print("Scheduled Memory Summary every 2 minutes.")
    print("-----------------------------\n")

def run_scheduler_loop():
    """
    Runs in a separate thread. This is the heartbeat that continuously checks for due tasks.
    
    CRITICAL FIX: Added try...except to catch errors in scheduled jobs, 
    preventing the entire thread from crashing.
    """
    while True:
        try:
            schedule.run_pending()
        except Exception as e:
            # We log the error but allow the loop to keep spinning
            print(f"[SCHEDULER ERROR] A scheduled job failed: {e}")
        time.sleep(1) # Prevents high CPU usage

# --- MAIN EXECUTION LOOP ---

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
                audio = r.listen(source) # This line blocks the main thread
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
    print("--- The Threaded Desktop Robot Initialized ---")
    
    # 1. Setup the Scheduler Rules
    setup_scheduler()

    # 2. Start the Scheduler in a separate Thread
    scheduler_thread = threading.Thread(target=run_scheduler_loop)
    scheduler_thread.daemon = True 
    scheduler_thread.start()
    
    # 3. Start the Main Voice Loop in the primary thread
    try:
        run_desktop_robot(MICROPHONE_INDEX)
    except Exception as e:
        print(f"A fatal error occurred during initialization: {e}")
        print("Please verify your microphone index and PyAudio installation.")
