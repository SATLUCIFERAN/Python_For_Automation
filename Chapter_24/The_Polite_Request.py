

import requests
import json 

# Define the URL of the API endpoint for one Pokémon.
url = "https://pokeapi.co/api/v2/pokemon/pikachu"

# Make the GET request to the API.

response = requests.get(url)

# Check if the request was successful.

if response.status_code == 200:    
    pokemon_data = response.json()    
    formatted_json = json.dumps(pokemon_data, indent=4)
    print("Raw JSON Data (Formatted):")
    print(formatted_json)
    print("---")
else:
    print(f"Error: Could not retrieve data. Status code:\
           {response.status_code}")