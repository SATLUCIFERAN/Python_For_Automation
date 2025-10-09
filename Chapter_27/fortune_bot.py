
import discord
import os
import random

# A list of mystic predictions for our bot to choose from!

fortunes = [
    "Your future is bright, but it requires a nap first.",
    "A journey awaits, but only after you finish that big-gulp soda.",
    "You will find what you are looking for, "
    "but it was in your other pocket the whole time.",
    "A strange cat will bring you good luck today.",
    "The stars say you should eat a cookie. A second one would be unwise."
]

# We must specify which events our bot will listen to.

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# This decorator tells our bot to listen for the "on_ready" event.
# This event fires when the bot has successfully connected to Discord.

@client.event
async def on_ready():    
    print(f'Logged in as {client.user}')
    print('Ready to tell some fortunes!')

# This decorator tells our bot to listen for the "on_message" event.
# This event fires whenever a new message is sent in a channel the bot can see.

@client.event
async def on_message(message):    
    if message.author == client.user:
        return   
    if message.content.lower().startswith('!fortune'):        
        fortune = random.choice(fortunes)      
        await message.channel.send(fortune)
try:
    client.run(os.environ.get('DISCORD_BOT_TOKEN'))
except Exception as e:
    print(f"Error running bot: {e}")
    print("Please make sure you have " \
          "a valid DISCORD_BOT_TOKEN environment variable set.")