
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Your email address and app password
sender_email = "your_email@gmail.com"
receiver_email = "recipient_email@gmail.com"
password = "your_app_password" # Use an app password, NOT your main password


# Create a message object
msg = MIMEMultipart()
msg['From'] = sender_email
msg['To'] = receiver_email
msg['Subject'] = "A Quick Note from your Script"

# The body of the email
body = "Hello! This is a simple email sent with Python's smtplib library."
msg.attach(MIMEText(body, 'plain'))

# Connect to the SMTP server and send the email
try:
    # Use Gmail's SMTP server and port
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls() # Secure the connection
    server.login(sender_email, password)
    server.send_message(msg)
    print("Email sent successfully!")

except Exception as e:
    print(f"Error: {e}")

finally:
    # Close the connection
    server.quit()