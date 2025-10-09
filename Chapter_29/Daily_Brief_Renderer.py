
import requests
import datetime
import os
from jinja2 import Environment, FileSystemLoader

# --- The Data Gathering ---

def get_weather_data(city="New York"):   
    API_KEY = os.getenv('API_KEY')
    if not API_KEY:
        raise ValueError("API_KEY not found. Did you set it with setx?")
    api_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=imperial"    
    try:
        response = requests.get(api_url)        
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
        self.env = Environment(loader=FileSystemLoader('.'))

    def render_brief(self):       
        data = {}
        data["current_date"] = datetime.datetime.now().strftime("%A, %B %d, %Y")
        data["weather"] = get_weather_data()        
        if not data["weather"]:
            return None 
               
        template = self.env.get_template("morning_brief.html")        
        rendered_html = template.render(**data)        
        return rendered_html

    def save_to_file(self, html_content, filename="preview_brief.html"):       
        if not html_content:
            print("No HTML content to save. Exiting.")
            return

        with open(filename, "w", encoding="utf-8") as f:
            f.write(html_content)
        print(f"Your brief has been rendered and saved to '{filename}'!")
        print("Open this file in your browser to see the result.")

if __name__ == "__main__":
    brief = DailyBrief()
    html_output = brief.render_brief()
    brief.save_to_file(html_output)
