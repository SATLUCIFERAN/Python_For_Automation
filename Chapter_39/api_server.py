
from flask import Flask, request, jsonify
from datetime import datetime
from textblob import TextBlob
import os 
import webbrowser 

# --- CONFIGURATION ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MEMORY_FILE = os.path.join(BASE_DIR, "robot_memory.txt")

# --- UTILITY FUNCTIONS (MEMORY) ---

def get_note_count():
  """Reads the total number of notes in the memory file."""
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

# --- CORE FUNCTIONS (Refactored for Server) ---

def speak(text):
    """
    Refactored for server: Logs the intended response and returns the text
    for inclusion in the API response payload. (REPLACES pyttsx3 usage)
    """
    # Still prints for server log monitoring
    print(f"\n[BOT RESPONSE] {text}")
    # CRITICAL: Returns the text data instead of speaking it
    return text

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
    This logic remains the core intelligence.
  """
  original_text = command_text
  low = command_text.lower()
  tags = analyze_tags(original_text)

  intent = None
  trigger_word = None
  filler_verbs = {'please'}

  def next_token(i):
    return tags[i+1][0].lower() if i + 1 < len(tags) else ""

  # Step 1: Identify the main intent (Verb)
  for i, (word, tag) in enumerate(tags):
    wlow = word.lower()

    if wlow in {"launch", "record"} and tag in {"NN", "JJ"}:
      tag = "VB"

    if wlow == "shut" and next_token(i) == "down":
      trigger_word = "shut"
      intent = "exit"
      break

    if not tag.startswith('VB'):
      if tag == "MD" or (wlow == "would" and next_token(i) == "like"): continue 
      continue

    if wlow in filler_verbs: continue

    trigger_word = wlow

    # --- INTENT MAPPING ---
    if wlow in ['record', 'save', 'write', 'add']:
      intent = 'save_note'
    elif wlow in ['read', 'show', 'recall', 'get']:
      if 'note' in low or 'memory' in low:
        intent = 'read_notes'
    elif wlow in ['open', 'go', 'launch', 'browse', 'visit']:
      intent = 'open_site'
    elif wlow in ['search', 'look', 'find']:
      intent = 'search'
    elif wlow in ['tell', 'check', 'give']:
      if 'time' in low or 'hour' in low:
        intent = 'time'
    elif wlow in ['exit', 'shutdown', 'close', 'terminate', 'quit']:
      intent = 'exit'

    if intent: break

  # --- Step 2: Execute Command Based on Intent ---
  if not intent:
    return speak(f"I analyzed your command, but I couldn't determine the core action. I heard: {low}")

  elif intent == 'search':
    query = low.split(trigger_word, 1)[-1].strip()
    tokens = [t for t in query.split() if t not in {'for', 'up', 'please'}]
    query = " ".join(tokens).strip()
    if query:
      url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
      webbrowser.open(url) 
      return speak(f"Opening Google search for {query} now.")
    else:
      return speak("You asked me to search, but you didn't specify what for.")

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
      return speak(f"Opening the website {site} now.")
    else:
      return speak("Please tell me the name of the website you want to open.")

  elif intent == 'time':
    now = datetime.now()
    current_time = now.strftime("%I:%M %p")
    return speak(f"The current time is {current_time}.")

  elif intent == 'save_note':
    note_content = original_text.split(trigger_word, 1)[-1].strip()
    for phrase in ["that", "a note", "a reminder", "the fact", "to my memory"]:
      if note_content.lower().startswith(phrase):
        note_content = note_content[len(phrase):].strip()
    if note_content:
      return speak(save_note(note_content))
    else:
      return speak("What exactly do you want me to record?")

  elif intent == 'read_notes':
    return speak(read_notes())

  elif intent == 'exit':
        # Now returns a text response instead of raising SystemExit
    return speak("I cannot shut down the server, but I am ready to close your session.") 

  return speak(f"I successfully identified the intent to '{intent}', but the target was unclear.")

# --- FLASK SERVER IMPLEMENTATION (Replaces the entire threading/main loop section) ---
app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    """Ø The Health Check (GET) - Confirms the Embassy is open."""
    return "Robot Command API is running. Send a POST request to /api/command to interact.", 200

@app.route('/api/command', methods=['POST'])
def process_command():
    """
    Ø The Command Portal (POST) - Handles all client requests and dispatches to core logic.
    """
    try:
        # 1. Receive JSON and Validate (HTTP 400 Check)
        data = request.get_json()
        command_query = data.get('query', '')
        
        if not command_query:
            # Bad Request - Envelope was empty
            return jsonify({
                "status": "error", 
                "message": "Missing 'query' field in JSON request."
            }), 400

        # 2. Dispatch (WOW Line)
        response_text = handle_command(command_query)
        
        # 3. Issue JSON Receipt (Success)
        return jsonify({
            "status": "success",
            "query": command_query,
            "response": response_text
        })

    except Exception as e:
        # 4. Resilience: Catch crash and return clean error (HTTP 500 Check)
        print(f"[API ERROR] Unhandled exception during command processing: {e}")
        return jsonify({"status": "error", "message": f"Server processing error: {e}"}), 500

if __name__ == '__main__':
    print("--- Starting Robot API Server (http://127.0.0.1:5000) ---")
    # debug=True allows automatic reloading for development
    app.run(debug=True)
