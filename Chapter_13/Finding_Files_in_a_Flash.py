
from pathlib import Path

# The path to the folder we want to search in.
search_path = Path(r'C:\Users\ASUS\Desktop\python_book_6\Chapter_13')

# Use .glob() with a pattern to find all text files.
# The `**` means to search in subdirectories as well.
# The `*.txt` is our wildcard pattern.
text_files = list(search_path.glob('**/*.txt'))

# Let's see what we found!
if text_files:
    print("Found the following text files:")
    for file_path in text_files:
        print(f"- {file_path.name}")
else:
    print("No text files were found.")