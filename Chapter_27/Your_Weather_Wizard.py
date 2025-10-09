
import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Environment variables
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
OPENWEATHER_API_KEY = os.environ.get("OPENWEATHER_API_KEY")
WEATHER_API_URL = "http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hello! I am a Weather Bot. Send me a city name like this: /weather London")

# /weather command
async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    city = " ".join(context.args)
    if not city:
        await update.message.reply_text("Please provide a city. Example: /weather Paris")
        return

    url = WEATHER_API_URL.format(city=city, api_key=OPENWEATHER_API_KEY)
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        weather_description = data["weather"][0]["description"]
        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]

        message = (
            f"The weather in {city.title()} is currently:\n"
            f"☀️ Conditions: {weather_description}\n"
            f"🌡️ Temperature: {temperature:.1f}°C\n"
            f"🥶 Feels like: {feels_like:.1f}°C\n"
            f"💧 Humidity: {humidity}%"
        )

        await update.message.reply_text(message)

    except requests.exceptions.HTTPError:
        if response.status_code == 404:
            await update.message.reply_text(f"Sorry, I couldn't find the weather for '{city}'.")
        else:
            await update.message.reply_text("An HTTP error occurred.")
    except Exception as e:
        await update.message.reply_text(f"An unexpected error occurred: {e}")

# Main entry point
def main():
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("weather", weather))

    print("🤖 Weather Bot is running... Press CTRL+C to stop.")
    app.run_polling()

if __name__ == "__main__":
    main()
