
import requests
import os

def get_weather_data():     
    API_KEY = os.getenv('API_KEY')
    if not API_KEY:
        raise ValueError("API_KEY not found. Did you set it with setx?")
    
    city = "New York"    
    api_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=imperial"
    
    try:
        response = requests.get(api_url)
        # Raise an exception for bad status codes (e.g., 404 Not Found)
        response.raise_for_status() 
        
        # Parse the JSON response into a Python dictionary
        data = response.json()
        
        # Extract and clean the data we need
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

if __name__ == "__main__":
    weather = get_weather_data()
    if weather:
        print("Weather Data:")
        print(weather)
    else:
        print("Failed to get weather data.")
