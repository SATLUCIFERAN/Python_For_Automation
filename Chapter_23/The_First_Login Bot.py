
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Create a new instance of the Chrome driver.
# webdriver_manager automatically handles the download and setup.
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("http://the-internet.herokuapp.com/login")

# 1. Find the username input field and type the username.
# We'll find it by its 'id' attribute, which is 'username'.
username_field = driver.find_element(By.ID, "username")
username_field.send_keys("tomsmith")

# 2. Find the password input field and type the password.
# We'll find this one by its 'name' attribute, which is 'password'.
password_field = driver.find_element(By.NAME, "password")
password_field.send_keys("SuperSecretPassword!")

# 3. Find the login button and click it.
# We'll find the button by its CSS class.
login_button = driver.find_element(By.CLASS_NAME, "fa-sign-in")
login_button.click()

# Wait for the page to load and show the result.
time.sleep(5)

# Optional: Print the title of the new page to confirm login was successful.
print(f"Current page title: {driver.title}")

# Close the browser when done.
driver.quit()