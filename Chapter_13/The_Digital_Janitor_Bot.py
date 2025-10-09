
from pathlib import Path

# The path to the folder we want to clean.
# Feel free to change this to a messy folder of your own!
# We'll use the path you provided earlier.
target_folder = Path(r'C:\Users\ASUS\Desktop\python_book_6\Chapter_13\downloads_mess')

# Create the folder if it doesn't exist to prevent errors
target_folder.mkdir(exist_ok=True)

print(f"I'm now your digital janitor, organizing the mess in: {target_folder}")

# We'll use a dictionary to define our file categories.
# This makes our bot's logic easy to update and expand.
file_types = {
    'documents': ['.pdf', '.docx', '.txt', '.xlsx'],
    'images': ['.jpg', '.png', '.gif', '.svg'],
    'executables': ['.exe', '.dmg', '.pkg'],
    'archives': ['.zip', '.rar']
}

# The main loop! We'll iterate over every item in the folder.
for item in target_folder.iterdir():
    # We only want to process files, not subfolders.
    if item.is_file():
        # Get the file extension and make it lowercase to be safe.
        file_extension = item.suffix.lower()

        # Now, check which category this file belongs to.
        for folder_name, extensions in file_types.items():
            if file_extension in extensions:
                # Create the destination folder inside our target folder.
                destination_folder = target_folder / folder_name
                destination_folder.mkdir(exist_ok=True)
                
                # Move the file! This is the core automation step.
                item.rename(destination_folder / item.name)
                print(f"Moved '{item.name}' to '{destination_folder.name}'")
                
                # We found a match, so we can stop checking other categories.
                break
        else:
            # This 'else' belongs to the inner 'for' loop.
            # It runs if the inner loop finishes without a 'break'.
            print(f"Skipped '{item.name}' (unknown file type).")
            
print("\nMy work here is done. The folder is sparkling clean!")