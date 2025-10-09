
import os.path
import datetime
import google.oauth2.credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# A list of the public holidays we want to add.
# You can easily edit this list or load it from a file!
HOLIDAYS = [
    {"name": "New Year's Day", "date": "2025-01-01"},
    {"name": "Martin Luther King, Jr. Day", "date": "2025-01-20"},
    {"name": "Presidents' Day", "date": "2025-02-17"},
    {"name": "Memorial Day", "date": "2025-05-26"},
    {"name": "Juneteenth", "date": "2025-06-19"},
    {"name": "Independence Day", "date": "2025-07-04"},
    {"name": "Labor Day", "date": "2025-09-01"},
    {"name": "Veterans Day", "date": "2025-11-11"},
    {"name": "Thanksgiving Day", "date": "2025-11-27"},
    {"name": "Christmas Day", "date": "2025-12-25"},
]

# The API scopes we need. This tells Google what permissions our script needs.
# 'https://www.googleapis.com/auth/calendar.events' means "read and write events."
SCOPES = ["https://www.googleapis.com/auth/calendar.events"]

def get_google_service():
    """Authenticates with the Google API and returns the service object."""
    creds = None
    # We first look for a token file from a previous run.
    # This saves us from authenticating every time.
    if os.path.exists("token.json"):
        creds = google.oauth2.credentials.Credentials.from_authorized_user_file("token.json", SCOPES)
    
    # If no valid token exists, we start the authentication flow.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(google.auth.transport.requests.Request())
        else:
            # The script will open a browser window and ask for your permission.
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save the new token for the next time we run the script.
        with open("token.json", "w") as token:
            token.write(creds.to_json())
    
    # Build the service object for the Calendar API.
    return build("calendar", "v3", credentials=creds)

def main():
    """The main function to add the holidays to the calendar."""
    try:
        # Get the authenticated Google Calendar service.
        service = get_google_service()
        
        # Get the primary calendar ID (your main calendar).
        calendar_id = "primary"
        
        # Loop through our list of holidays.
        for holiday in HOLIDAYS:
            date = holiday["date"]
            name = holiday["name"]
            
            # Create the event body with all the details.
            event_body = {
                "summary": name,
                "start": {
                    "date": date,
                },
                "end": {
                    "date": date,
                },
                "reminders": {
                    "useDefault": False,
                    "overrides": [
                        {"method": "popup", "minutes": 60 * 24},
                        {"method": "email", "minutes": 60 * 24 * 7},
                    ],
                },
            }
            
            print(f"Adding '{name}' to your calendar...")
            
            # The 'events.insert' is the magic command.
            # It sends our event body to your calendar.
            event = service.events().insert(
                calendarId=calendar_id, body=event_body
            ).execute()
        
        print("\nAll holidays have been added to your calendar!")
        
    except HttpError as error:
        print(f"An error occurred: {error}")

if __name__ == "__main__":
    main()