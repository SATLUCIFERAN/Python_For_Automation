import time
import os
import json
from flask import Flask, request, jsonify
from flask_cors import CORS

# --- CONFIGURATION ---
# IMPORTANT FIX: Use an absolute path to prevent file location confusion
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MEMORY_FILE = os.path.join(BASE_DIR, "robot_memory.json")

# --- UTILITY FUNCTIONS ---

def load_memory():
    """Loads notes from the memory file."""
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, 'r') as f:
                # Flask's debug mode might leave an empty file, leading to JSONDecodeError
                file_content = f.read()
                if not file_content:
                    return []
                return json.loads(file_content)
        except (json.JSONDecodeError, FileNotFoundError, PermissionError) as e:
            # Handle empty, corrupted, or permission denied issues gracefully
            print(f"[MEMORY WARNING] Failed to load memory: {e}. Starting with empty notes.")
            return []
    return []

def save_memory(notes):
    """Saves notes to the memory file."""
    try:
        with open(MEMORY_FILE, 'w') as f:
            json.dump(notes, f, indent=4)
    except PermissionError as e:
        print(f"[MEMORY ERROR] Failed to save memory due to permission error: {e}")

def save_note(query_text):
    """Extracts and saves a note from the command query."""
    # We strip the "save a note about" part for cleaner history
    note_content = query_text.replace("save a note about", "").strip()

    notes = load_memory()
    notes.append({
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "content": note_content
    })
    save_memory(notes)
    # Confirmation includes "Save complete."
    return f"Success! I have saved your note: '{note_content}'. Save complete."

def read_notes():
    """Reads the last three notes from memory and formats them cleanly."""
    notes = load_memory()
    if not notes:
        return "I found no notes in your memory file."

    latest_notes = notes[-3:]
    response_lines = []
    response_lines.append(f"**--- Your {len(notes)} Stored Notes ---**")
    for i, n in enumerate(latest_notes):
        response_lines.append(f"\n**Note {i+1}:** {n['content']}")
        response_lines.append(f"*(Timestamp: {n['timestamp']})*")
    return "\n".join(response_lines)

def get_current_time():
    """Returns the current time."""
    current_time = time.strftime("%I:%M:%S %p")
    return f"The current time is {current_time}."

def handle_command(text):
    """The core logic that routes the command to the correct function."""
    text_lower = text.lower()

    if "save a note" in text_lower or "save note" in text_lower:
        return save_note(text)
    elif "read my notes" in text_lower or "read notes" in text_lower:
        return read_notes()
    elif "tell me the time" in text_lower or "what time is it" in text_lower:
        return get_current_time()
    elif "exit" in text_lower or "quit" in text_lower:
        return "System shutdown command received. Server remains online, but client may disconnect."
    else:
        return f"I am unable to process the command: '{text}'. Try 'Tell me the time' or 'Read my notes'."

# --- FLASK APPLICATION SETUP ---

app = Flask(__name__)
CORS(app)

@app.route('/', methods=['GET'])
def health_check():
    """Simple health check endpoint."""
    return "Robot API Server is running.", 200

@app.route('/api/command', methods=['POST'])
def process_command():
    """Main endpoint to receive and process robot commands."""
    try:
        data = request.get_json()
        command_query = data.get('query')
        if not command_query:
            return jsonify({"status": "error", "message": "Missing 'query' field in JSON request."}), 400

        response_text = handle_command(command_query)
        print(f"[BOT RESPONSE] {response_text}")

        return jsonify({
            "status": "success",
            "response": response_text
        }), 200

    except Exception as e:
        print(f"[API ERROR] Fatal error processing request: {e}")
        return jsonify({
            "status": "error",
            "message": "A critical internal server error occurred."
        }), 500

if __name__ == '__main__':
    print("--- Starting Robot API Server (http://127.0.0.1:5000) ---")
    app.run(debug=True)
