import psutil
import time
from subprocess import Popen
from psutil import NoSuchProcess, TimeoutExpired

def launch_and_terminate_notepad():
    """
    Launches Notepad, extracts its PID, monitors it, and then ensures it stops.
    This version includes a PAUSE for real-time PID verification via Task Manager.
    """
    print("--- Starting Janitor Ritual: PID Termination (Paused) ---")

    # 1. LAUNCH and CAPTURE PID
    print("Action: Launching Notepad...")
    process_handle = Popen(["notepad.exe"])
    target_pid = process_handle.pid
    
    print(f"Success: Notepad launched with PID: {target_pid}")
    
    # Wait for a moment to ensure Notepad is fully running
    time.sleep(1.5) 

    # -----------------------------------------------------------
    # *** PAUSE FOR PID VERIFICATION ***
    # -----------------------------------------------------------
    input("\n<<< PAUSED >>> Press Enter now to find this PID in Task Manager and initiate termination...")
    
    # 2. MONITORING THE PROCESS (The Watchdog Step)
    try:
        # Create a psutil Process object using the unique PID
        target_process = psutil.Process(target_pid)
        print(f"\nWatchdog: Found process '{target_process.name()}' with status '{target_process.status()}'")
        
        # CPU WARM-UP RITUAL: Call once to prime the counter, sleep briefly, then measure.
        target_process.cpu_percent(interval=None) 
        time.sleep(0.1) 

        # Monitor CPU and Memory usage *before* termination
        cpu_usage = target_process.cpu_percent(interval=None)
        mem_usage_mb = target_process.memory_info().rss / (1024 ** 2) 
        print(f"Metrics: CPU={cpu_usage:.1f}%, Memory={mem_usage_mb:.2f} MB")
        
        # 3. TERMINATE THE PROCESS (Forceful Cleanup)
        print("Action: Initiating forceful termination using PID...")
        target_process.terminate()
        
        # PROFESSIONAL SAFEGUARD: Wait for process to exit, escalating if it times out.
        try:
            # Wait up to 5 seconds for the process to exit and release resources
            target_process.wait(timeout=5)
            
        except TimeoutExpired:
            # If termination fails within 5s, escalate to the immediate 'kill' command
            print("Warning: Process non-responsive. Escalating to immediate kill().")
            target_process.kill()
            target_process.wait(timeout=5) 
            
        # Clean up any children (omitted simple apps like notepad)
        
        print("Success: Process exited and resources released.")

    except NoSuchProcess:
        # This will likely execute due to the race condition, confirming success.
        print(f"Error: Process with PID {target_pid} was not found or already exited (Termination successful).")
    except Exception as e:
        print(f"An unexpected error occurred during termination: {e}")

    print("--- Janitor Ritual Complete ---")

if __name__ == "__main__":
    launch_and_terminate_notepad()
