

import os
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler


app = App(
    token=os.environ.get("SLACK_BOT_TOKEN"),
    signing_secret=os.environ.get("SLACK_SIGNING_SECRET")
)


@app.event("app_mention")
def handle_mentions(event, say):
    text = event.get("text", "").lower()
    if "ping" in text:
        say("Pong!")

# Start app with Socket Mode
if __name__ == "__main__":
    app_token = os.environ.get("SLACK_APP_TOKEN")
    if not app_token or not os.environ.get("SLACK_BOT_TOKEN"):
        print("Missing environment variables. Did you set them in PowerShell?")
    else:
        SocketModeHandler(app, app_token).start()
