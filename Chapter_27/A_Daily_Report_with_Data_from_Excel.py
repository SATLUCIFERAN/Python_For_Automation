
import os
import slack_sdk
from datetime import date
import openpyxl

# Set your channel ID and bot token as environment variables
channel_id = os.environ.get("SLACK_CHANNEL_ID")
client = slack_sdk.WebClient(token=os.environ.get("SLACK_BOT_TOKEN"))

def send_complex_report():
    # --- Get Today's Date and Construct the Filename ---
    today = date.today()
    report_filename = today.strftime("report_%Y-%m-%d.xlsx")
    formatted_date = today.strftime("%B %d, %Y")

    try:
        # --- Load and Read Data from the Excel File ---
        workbook = openpyxl.load_workbook(report_filename)
        sheet = workbook.active
        
        # Read the values from the specified cells
        tasks_completed = sheet['A1'].value
        bugs_fixed = sheet['B1'].value
        customer_tickets_resolved = sheet['C1'].value
        current_sprint_progress = sheet['D1'].value

        # --- Build the Rich Message Content Using Slack's Block Kit ---
        
        message_blocks = [
            {
                "type": "header",
                "text": {
                    "type": "plain_text",
                    "text": f"Project Status Report: {formatted_date}",
                    "emoji": True
                }
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"Hey team, here's a detailed overview of our progress today. \n\n*Current Sprint Progress: {current_sprint_progress}%*"
                }
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"```{'█' * (current_sprint_progress // 10)}{'░' * (10 - (current_sprint_progress // 10))}```"
                }
            },
            {
                "type": "section",
                "fields": [
                    {
                        "type": "mrkdwn",
                        "text": f"*Tasks Completed:*\n:white_check_mark: {tasks_completed}"
                    },
                    {
                        "type": "mrkdwn",
                        "text": f"*Bugs Fixed:*\n:bug: {bugs_fixed}"
                    },
                    {
                        "type": "mrkdwn",
                        "text": f"*Customer Tickets:*\n:ticket: {customer_tickets_resolved}"
                    },
                    {
                        "type": "mrkdwn",
                        "text": "*Next Milestones:*\n- Project X release\n- Onboarding complete"
                    }
                ]
            },
            {"type": "divider"},
            {
                "type": "context",
                "elements": [
                    {
                        "type": "mrkdwn",
                        "text": "✨ Generated automatically by the Python Automator Bot"
                    }
                ]
            }
        ]
        
        # Call the chat.postMessage method with the formatted message
        response = client.chat_postMessage(
            channel=channel_id,
            blocks=message_blocks,
            text=f"Daily Report - {formatted_date}"
        )
        print(f"Message sent: {response['ts']}")

        # --- Attach the Excel file to the message ---
        with open(report_filename, 'rb') as file_content:
            client.files_upload_v2(
                channel=channel_id,
                file=file_content,
                title=f"Daily Report - {formatted_date}"
            )
        print(f"File attached: {report_filename}")


    except FileNotFoundError:
        print(f"Error: The file '{report_filename}' was not found. Please make sure the report exists for today's date.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# This part will run the function when the script is executed
if __name__ == "__main__":
    if not channel_id or not os.environ.get("SLACK_BOT_TOKEN"):
        print("Missing environment variables. Did you set them in PowerShell?")
    else:
        send_complex_report()