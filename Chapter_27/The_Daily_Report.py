
import os
import slack_sdk

# Use an environment variable for security.
# On first run, replace the token in os.environ with your actual token.
# You can also just paste the token directly, but this is a safer practice.
# SLACK_BOT_TOKEN = "xoxb-YOUR-TOKEN-GOES-HERE"
# client = slack_sdk.WebClient(token=SLACK_BOT_TOKEN)

client = slack_sdk.WebClient(token=os.environ.get("SLACK_BOT_TOKEN"))

# The ID of the channel where you want to post the message.
# You can find this by right-clicking a channel in Slack and choosing "Copy link."
# The ID is the string of characters that starts with "C" or "G".
channel_id = "#your-bot-channel" # Or use a channel ID like 'C1234567890'

# The message content, formatted for Slack.
message = [
    {
        "type": "header",
        "text": {
            "type": "plain_text",
            "text": "📊 Daily Productivity Report 📈"
        }
    },
    {
        "type": "section",
        "text": {
            "type": "mrkdwn",
            "text": "*Here's a quick summary of yesterday's stats:*"
        }
    },
    {
        "type": "section",
        "fields": [
            {
                "type": "mrkdwn",
                "text": "*Tasks Completed:*\n:white_check_mark: 7"
            },
            {
                "type": "mrkdwn",
                "text": "*Tickets Closed:*\n:rocket: 12"
            }
        ]
    }
]

# Send the message!
try:
    response = client.chat_postMessage(
        channel=channel_id,
        text="📊 Daily Productivity Report 📈",
        blocks=message
    )
    print("Message sent successfully!")

except Exception as e:
    print(f"Error: {e}")