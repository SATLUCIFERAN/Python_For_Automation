import time, os, json
from flask import Flask, request, jsonify
from flask_cors import CORS

# --- CONFIG: store data OUTSIDE the project so Live Server won't reload ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(os.environ.get("LOCALAPPDATA", BASE_DIR), "robot_api_data")
os.makedirs(DATA_DIR, exist_ok=True)
MEMORY_FILE = os.path.join(DATA_DIR, "robot_memory.json")

# --- MEMORY UTILS ---
def load_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                txt = f.read().strip()
                return json.loads(txt) if txt else []
        except Exception as e:
            print(f"[MEMORY WARNING] {e}; starting empty.")
    return []

def save_memory(notes):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(notes, f, indent=2, ensure_ascii=False)

def save_note(q):
    content = (
        q.lower()
         .replace("save a note about", "")
         .replace("save note about", "")
         .replace("save a note", "")
         .replace("save note", "")
         .strip()
    )
    notes = load_memory()
    notes.append({"timestamp": time.strftime("%Y-%m-%d %H:%M:%S"), "content": content or q})
    save_memory(notes)
    return "Success! I have saved your note. Save complete."

def read_notes():
    notes = load_memory()
    if not notes: return "I found no notes in your memory file."
    latest = notes[-3:]
    lines = [f"**--- Your {len(notes)} Stored Notes ---**"]
    for i, n in enumerate(latest, 1):
        lines += [f"\n**Note {i}:** {n['content']}", f"*(Timestamp: {n['timestamp']})*"]
    return "\n".join(lines)

def get_time(): return f"The current time is {time.strftime('%I:%M:%S %p')}."

def handle_command(text: str):
    t = text.lower()
    if "save" in t and "note" in t: return save_note(text)
    if "read my notes" in t or "read notes" in t: return read_notes()
    if "tell me the time" in t or "what time" in t: return get_time()
    if "exit" in t or "quit" in t: return "System shutdown command received."
    return f"I am unable to process the command: '{text}'. Try 'Tell me the time' or 'Read my notes'."

# --- FLASK ---
app = Flask(__name__)
CORS(app)

@app.get("/")
def health(): return ("Robot API Server is running.", 200)

@app.post("/api/command")
def command():
    try:
        data = request.get_json(silent=True) or {}
        q = (data.get("query") or "").strip()
        if not q:
            return jsonify({"status":"error","message":"Missing 'query' field in JSON request."}), 400
        resp = handle_command(q)
        print(f"[BOT RESPONSE] {resp}")
        return jsonify({"status":"success","response":resp}), 200
    except Exception as e:
        print(f"[API ERROR] {e}")
        return jsonify({"status":"error","message":"A critical internal server error occurred."}), 500

if __name__ == "__main__":
    print("--- Starting Robot API Server (http://127.0.0.1:5000) ---")
    app.run(debug=True)
