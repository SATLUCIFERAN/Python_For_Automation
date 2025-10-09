
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException
import time

# Set up the driver
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("http://the-internet.herokuapp.com/dynamic_loading/1")

try:
    # This will fail because the element's ID is different.
    # It will trigger the NoSuchElementException.
    start_button = driver.find_element(By.ID, "non-existent-id")
    start_button.click()

except NoSuchElementException:
    print("Caught an error: Could not find the element. The website layout may have changed.")

except Exception as e:
    print(f"An unexpected error occurred: {e}")

finally:
    driver.quit()