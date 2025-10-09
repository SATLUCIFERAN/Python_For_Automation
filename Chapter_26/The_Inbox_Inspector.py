
import imaplib
import email

# Your email credentials (use a secure App Password!)
sender_email = "your_email@gmail.com"
app_password = "your_app_password"

# Connect to the IMAP server
mail = imaplib.IMAP4_SSL("imap.gmail.com")

try:
    # Log in to your account
    mail.login(sender_email, app_password)
    print("Login successful!")

    # Select the mailbox (e.g., 'inbox')
    mail.select("inbox")

    # Search for all unread emails
    status, messages = mail.search(None, '(UNSEEN)')
    email_ids = messages[0].split()

    # Loop through the unread messages
    for e_id in email_ids:
        # Fetch the email data by its ID
        status, message_data = mail.fetch(e_id, '(RFC822)')
        
        # Parse the email content
        raw_email = message_data[0][1]
        msg = email.message_from_bytes(raw_email)
        
        # Print the sender and subject
        print("-" * 40)
        print(f"From: {msg['from']}")
        print(f"Subject: {msg['subject']}")

        # Get the body of the email
        for part in msg.walk():
            # Check for plain text body
            if part.get_content_type() == "text/plain":
                body = part.get_payload(decode=True).decode('utf-8')
                print(f"Body: {body[:200]}...") # Print first 200 characters
                break # Stop after finding the first part

finally:
    # Close the connection and log out
    mail.close()
    mail.logout()