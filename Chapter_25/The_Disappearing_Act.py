
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Set up the driver with the service manager
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

# Go to a page that has a dynamically loading element
driver.get("http://the-internet.herokuapp.com/dynamic_loading/1")

# Set up a wait object with a timeout of 10 seconds.
wait = WebDriverWait(driver, 10)

try:
    # Tell the bot to wait for the "Start" button to appear.
    start_button = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#start button")))
    print("Found the 'Start' button!")
    start_button.click()

    # Now wait for the "Hello World!" text to appear and be visible.
    hello_world_text = wait.until(EC.text_to_be_present_in_element((By.ID, "finish"), "Hello World!"))
    
    # We can then find the element again to print its text, which is now guaranteed to be there.
    element = driver.find_element(By.ID, "finish")
    print(f"Text found: {element.text}")

finally:
    # Always make sure to close the browser.
    driver.quit()