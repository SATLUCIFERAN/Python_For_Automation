
import os
import datetime

# 1. Get today's date and format it.
# We're creating a "box" called `today_date` and putting the formatted date inside.
today_date = datetime.date.today().strftime("%Y-%m-%d")

# 2. Define the path for the new folder.
# The 'f' at the beginning of the string lets us easily insert our variables.
# You can change this path to any folder you want, e.g., 'C:\Users\YourName\Documents\New_Reports'
folder_path = f"C:\\Users\\ASUS\\Desktop\\python_book_6\\Chapter_4\\Daily_{today_date}"

# 3. Create the folder.
# This function is the real hero. It checks if the folder exists and creates it if not.
os.makedirs(folder_path, exist_ok=True)

# 4. Tell the human what happened.
print(f"Success! Folder '{folder_path}' created.")