
import schedule
import time
import datetime

def reminder_task():
    print(f"[{datetime.datetime.now()}]" 
           "This is your daily reminder to back up your files!")
    print("Task complete. I'll check in again tomorrow.")

print("Starting the Reminder Bot. It will check the time every minute...")
schedule.every(5).seconds.do(reminder_task)
while True:
    schedule.run_pending()
    time.sleep(1) 




