
# Chapter 41: Scheduling Like a Ninja - The 'schedule' Library

import schedule
import time
from datetime import datetime

# --- 1. Define the Automated Functions ---

def check_weather():
    """Simulates checking and reporting the weather."""
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] TASK 1: Checking Weather... (Cloudy, 15°C)")

def check_new_emails():
    """Simulates running an email check routine."""
    current_time = datetime.now().strftime("%H:%M:%S")
    print(f"[{current_time}] TASK 2: Checking Emails... (2 new messages received)")

# --- 2. Define the Schedule ---

# Schedule the check_weather function to run every 10 seconds.
print("Scheduling: Check weather every 10 seconds.")
schedule.every(10).seconds.do(check_weather)

# Schedule the check_new_emails function to run every minute.
print("Scheduling: Check emails every 1 minute.")
schedule.every(1).minutes.do(check_new_emails)

# Schedule a task to run exactly at 10:30 AM every day.
print("Scheduling: Say good morning every day at 10:30.")
schedule.every().day.at("10:30").do(lambda: print("[10:30 AM ALERT] Good morning! Time for coffee."))


# --- 3. The Continuous Execution Loop ---

print("\nScheduler initialized. Running tasks...")
print("Press Ctrl+C to stop.\n")

while True:
    # This is the CRITICAL line: it checks if any scheduled task is due to run.
    schedule.run_pending()
    
    # We use a short sleep to prevent the loop from consuming too much CPU.
    # The smaller the sleep, the faster the scheduler reacts when a job is due.
    time.sleep(1) 
