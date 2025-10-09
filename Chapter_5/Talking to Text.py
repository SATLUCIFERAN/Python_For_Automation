
first_name = "Ned"
last_name = "Stark"
email_address = "Ned_Headless@example.com"
welcome_message = "Welcome to the Automation Club! We're thrilled to have you."

# Now let's combine these strings to create a full email draft.
# The `+` operator joins strings together.
# Notice the spaces in the quotes! Without them, the words would stick together.
full_name = first_name + " " + last_name

# F-strings (remember them?) make this even easier!
full_email_draft = f"Hello {full_name},\n\n{welcome_message}\n\nYour username is: {email_address}\n\nBest,\nYour Automated Assistant"

print(full_email_draft)
