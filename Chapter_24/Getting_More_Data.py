
import requests

# A list of 10 Pokémon we want to get data for.
pokemon_list = ['pikachu', 'charizard', 'bulbasaur', 'squirtle', 'mewtwo', 'snorlax', 'eevee', 'gengar', 'lugia', 'ho-oh']

print("--- Fetching data with `requests` (one by one) ---")

# We will loop through each Pokémon in our list.
for pokemon_name in pokemon_list:
    # Define the URL of the API endpoint.
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"

    # Make the GET request to the API.
    response = requests.get(url)

    # Check if the request was successful.
    if response.status_code == 200:
        # Convert the JSON response into a Python dictionary.
        pokemon_data = response.json()

        # Access a specific piece of data.
        name = pokemon_data['name']
        first_ability = pokemon_data['abilities'][0]['ability']['name']

        print(f"Name: {name.capitalize()}")
        print(f"First Ability: {first_ability.capitalize()}")
        print("---")

    else:
        print(f"Error: Could not retrieve data for {pokemon_name}. Status code: {response.status_code}")