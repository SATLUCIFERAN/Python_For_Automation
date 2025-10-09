
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

# Set up the driver
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("http://the-internet.herokuapp.com/large")

try:
    # Find an element that's likely at the bottom of the page.
    footer_element = driver.find_element(By.ID, "page-footer")

    # Use JavaScript to scroll the element into view.
    driver.execute_script("arguments[0].scrollIntoView(true);", footer_element)
    print("Scrolled to the footer element.")
    
    # Optional: Wait a moment to see the result
    time.sleep(2)

finally:
    driver.quit()