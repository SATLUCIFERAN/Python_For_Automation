

# Our filename. Let's make it a file that might not exist.
file_name = "my_report.txt"

try:
    # We put the risky code here. This might fail if the file is missing.
    with open(file_name, 'r') as file:
        content = file.read()
        print("Success! I found and read the file.")
        # Let's show the first 20 characters of the file.
        print(f"File content starts with: '{content[:20]}'")

# This block will run ONLY if a FileNotFoundError occurs.
except FileNotFoundError:
    print(f"Uh oh! It seems the file '{file_name}' does not exist.")
    print("Please make sure the file is in the correct folder and try again.")
    content = None # Set content to a safe value so the program can continue if needed.
    
# This block will always run, no matter what.
finally:
    print("Execution complete. The script has handled the result.")