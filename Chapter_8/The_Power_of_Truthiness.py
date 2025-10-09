
# Imagine a list of files to process. Sometimes it's empty!
files_to_process = [] # This is an empty list, which is 'falsy'.

# The 'if' statement automatically checks if the list has anything in it.
if files_to_process:
    # This code only runs if the list is NOT empty.
    print(f"I found {len(files_to_process)} files to process! Starting now...")
else:
    # This code runs if the list IS empty.
    print("Looks like there's nothing to do. Taking a coffee break.")