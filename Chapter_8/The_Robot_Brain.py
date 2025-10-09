
import datetime

# 1. Get the current hour of the day (e.g., 9 for 9 a.m., 15 for 3 p.m.).
current_hour = datetime.datetime.now().hour

# 2. Use 'if/elif/else' to make a decision based on the hour.
# This is our 'guard' in action!
if current_hour < 12:
    # If the current hour is less than 12, it's morning.
    print("Good morning! Let's get to work.")
elif current_hour < 18:
    # If it's not morning, check if it's less than 6 p.m.
    print("Good afternoon! Hope your day is going well.")
else:
    # If neither of the above were true, it must be evening or night.
    print("Good evening! Time to wind down.")