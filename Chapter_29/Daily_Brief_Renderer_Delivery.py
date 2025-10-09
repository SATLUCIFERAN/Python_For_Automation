
import requests
import datetime
import os
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from jinja2 import Environment, FileSystemLoader

# --- The Data Gathering ---


def get_weather_data(city="New York"):
    """
    Fetches weather data from the OpenWeatherMap API.
    Returns a dictionary of cleaned weather data, or None on failure.
    """
    API_KEY = os.getenv('API_KEY')
    if not API_KEY:
        raise ValueError("API_KEY not found. Did you set it with setx?")
    # Use HTTPS + params (less error-prone)
    api_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": API_KEY, "units": "imperial"}
    
    try:
        response = requests.get(api_url, params=params)
        response.raise_for_status()
        data = response.json()
        
        weather_data = {
            "city": data["name"],
            "temperature": round(data["main"]["temp"]),
            "description": data["weather"][0]["description"].title(),
            "humidity": data["main"]["humidity"],
            "wind_speed": round(data["wind"]["speed"]),
        }
        return weather_data
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return None

# --- The Daily Brief Class ---
class DailyBrief:
    def __init__(self):
        # Set up Jinja2 to look for templates in the current directory.
        self.env = Environment(loader=FileSystemLoader('.'))

    def render_brief(self):
        """
        Gathers data and renders the HTML template.
        Returns the rendered HTML as a string.
        """
        data = {}
        data["current_date"] = datetime.datetime.now().strftime("%A, %B %d, %Y")
        data["weather"] = get_weather_data()
        
        if not data["weather"]:
            return None  # Exit if data fetching failed.

        template = self.env.get_template("morning_brief.html")
        rendered_html = template.render(**data)
        return rendered_html

    def save_to_file(self, html_content, filename="preview_brief.html"):
        """Saves the rendered HTML to a file for preview."""
        if not html_content:
            print("No HTML content to save. Exiting.")
            return

        with open(filename, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"Your brief has been rendered and saved to '{filename}'!")
        print("Open this file in your browser to see the result.")

    def send_email(self, html_content, to_email="your_email@example.com"):
        """Sends the rendered HTML as an email."""
        if not html_content:
            print("No content to send. Exiting.")
            return

        sender_email = os.getenv('SENDER_EMAIL')
        # Strip spaces just in case Google showed the app password grouped
        password = os.getenv('EMAIL_PASSWORD', '').replace(' ', '')
        
        if not sender_email or not password:
            print("Email credentials not found. Please set SENDER_EMAIL and EMAIL_PASSWORD.")
            return

        # If user forgot to pass a real recipient, send to self
        if to_email == "your_email@example.com":
            to_email = sender_email

        message = MIMEMultipart("alternative")
        message["Subject"] = f"Your Daily Briefing for {datetime.datetime.now().strftime('%A, %B %d')}"
        message["From"] = sender_email
        message["To"] = to_email
        message.attach(MIMEText(html_content, "html"))
        
        print(f"Sending email from {sender_email} to {to_email}...")  # small debug

        context = ssl.create_default_context()
        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
                server.login(sender_email, password)
                server.sendmail(sender_email, to_email, message.as_string())
            print("Email sent successfully!")
        except smtplib.SMTPAuthenticationError:
            print("Failed to authenticate. Please check your email and App Password.")
        except Exception as e:
            print(f"An error occurred while sending the email: {e}")

if __name__ == "__main__":
    brief = DailyBrief()
    html_output = brief.render_brief()
    if html_output:
        brief.save_to_file(html_output)
        # No hardcoded recipient: will default to your own address if omitted
        brief.send_email(html_output)
