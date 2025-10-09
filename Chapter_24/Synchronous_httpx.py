
import httpx

url = "https://pokeapi.co/api/v2/pokemon/pikachu"
response = httpx.get(url)

if response.status_code == 200:
    pokemon_data = response.json()
    print(f"Name: {pokemon_data['name'].capitalize()}")



    