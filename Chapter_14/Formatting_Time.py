
import datetime

# Create a datetime object for right now
now = datetime.datetime.now()

# Format it into a human-readable string
formatted_string = now.strftime("Today is %A, %B %d, %Y. It's %I:%M %p.")

print(formatted_string)
# Output: Today is Sunday, September 14, 2025. It's 08:07 PM.