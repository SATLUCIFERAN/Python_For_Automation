
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
from selenium.common.exceptions import NoAlertPresentException

# Set up the driver
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("http://the-internet.herokuapp.com/javascript_alerts")

try:
    # Click the button that triggers the alert.
    alert_button = driver.find_element(By.CSS_SELECTOR, 'button[onclick="jsAlert()"]')
    alert_button.click()

    # Pause briefly to ensure the alert has appeared.
    time.sleep(1)

    # Switch to the active alert.
    alert_window = driver.switch_to.alert

    # Get the text of the alert.
    print(f"Alert text: {alert_window.text}")

    # Accept the alert (click OK).
    alert_window.accept()
    print("Alert accepted.")

except NoAlertPresentException:
    print("No alert was present.")

finally:
    driver.quit()