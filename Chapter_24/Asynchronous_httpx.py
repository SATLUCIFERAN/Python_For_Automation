
import httpx
import asyncio
import time

async def get_pokemon(client, pokemon_name):
    """Fetches data for a single Pokémon."""
    print(f"Starting to fetch: {pokemon_name}")
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}"
    response = await client.get(url)
    data = response.json()
    print(f"Finished fetching: {pokemon_name}")
    return data['abilities'][0]['ability']['name']

async def main():
    """Main function to run the asynchronous requests."""
    pokemon_list = ['pikachu', 'charizard', 'bulbasaur', 'squirtle', 
                    'mewtwo', 'snorlax', 'eevee', 'gengar', 'lugia', 'ho-oh']

    async with httpx.AsyncClient() as client:
        tasks = [get_pokemon(client, name) for name in pokemon_list]
        abilities = await asyncio.gather(*tasks)
    
    print("\n--- All Abilities Fetched ---")
    for name, ability in zip(pokemon_list, abilities):
        print(f"{name.capitalize()}'s first ability is: {ability.capitalize()}")

if __name__ == "__main__":
    start_time = time.time()
    asyncio.run(main())
    end_time = time.time()
    print(f"\nTotal time taken: {end_time - start_time:.2f} seconds")