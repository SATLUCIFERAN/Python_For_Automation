
from pathlib import Path
from threading import Thread
from playsound import playsound

def launch_voice_alert(audio_file="alert.mp3"):
    """
    Demonstrate non-blocking vs blocking playback using threading to ensure 
    stability and avoid the Windows MCI alias conflicts (Error 265).
    
    This function uses a background thread to reliably execute a blocking sound 
    command, achieving true, stable non-blocking behavior for the main script.
    
    Args:
        audio_file (str): The name of the audio file to play (e.g., 'alert.mp3').
    """
    print("--- Starting Audible Alert Protocol ---")

    # Use an absolute, normalized path (helps system drivers on Windows)
    audio_path = Path(audio_file).resolve()
    if not audio_path.exists():
        print(f"Error: Audio file '{audio_path}' not found. Did you run the synthesis script first?")
        return

    # --- SEQUENCE 1: NON-BLOCKING DEMONSTRATION (The Digital Feint) ---
    print("\n[Sequence 1] Initiating NON-BLOCKING playback via Thread...")

    # Define a helper function that performs the action we want (playing the sound)
    # Crucially, we use the stable, blocking mode (block=True) inside this function.
    def _play_blocking():
        playsound(str(audio_path), block=True)

    # Create a new background thread (t) and assign the stable blocking function as its task.
    t = Thread(target=_play_blocking, daemon=True)
    
    # Starts the sound in the background lane. The main script immediately proceeds.
    t.start()

    # Proof of concurrency: This print statement executes immediately.
    print("STATUS: Script is already executing the next command while sound plays.")

    # Mandatory Synchronization Point (The Cleanup):
    # We must wait for the background thread to finish and release the file alias.
    print("CLEANUP: Waiting for background playback to finish (joining thread to release alias).")
    t.join()  # This guarantees the alias is released, preventing Error 265.

    # --- SEQUENCE 2: BLOCKING DEMONSTRATION (The Reliable Halt) ---
    print("\n[Sequence 2] Initiating BLOCKING playback (Script will halt entirely here)...")
    
    # This call now works perfectly because the resource was cleaned up by t.join() above.
    playsound(str(audio_path), block=True)
    
    print("STATUS: Blocking playback finished. Script resumes execution.")

if __name__ == "__main__":
    launch_voice_alert()
