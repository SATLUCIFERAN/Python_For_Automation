
# A list of our new music tracks
track_files = ["My-Favorite-Song_DEMO.mp3", "Track_2-Final_Mix.mp3", "track-three_v3.mp3"]

print("Starting the music organization process...")

# For each file in our list, we will perform a specific action
for file_name in track_files:
    # We can use an f-string to give us progress updates
    print(f"Now organizing the file: {file_name}")

    # Now we'll use string methods to create a clean, standardized name
    standardized_name = file_name.replace("_", "-").lower()

    # In a real script, we would use a function to rename the file here.
    # We'll just print the new name for now to see the result.
    print(f"Renamed '{file_name}' to '{standardized_name}'")

print("All tracks have been processed. Time to listen to some music.")