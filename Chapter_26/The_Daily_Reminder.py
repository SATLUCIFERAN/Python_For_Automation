

import yagmail

sender = "your_email@gmail.com"
app_password = "your_16char_password"
recipient = "recipient_email@hotmail.com"

subject = "🧘 Your Daily Dose of Zen 🧘"
body = "\n\n".join([
    "Hello from your Python bot!",
    "It's time to take a moment and breathe.",
    "Today's quote:",
    "“The best way to get started is to quit talking and begin doing.”",
    "— Walt Disney",
    "Reminder: Don't forget to take a break!"
])

try:
    yag = yagmail.SMTP(user=sender, password=app_password)
    yag.send(to=recipient, subject=subject, contents=body)
    print("Email sent successfully with yagmail!")
except Exception as e:
    print(f"Error: Could not send email. {e}")


