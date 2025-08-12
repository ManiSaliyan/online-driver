from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

# Configure Chrome options for headless server use
chrome_options = Options()
chrome_options.add_argument("--headless")  # Run without UI
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--window-size=1920,1080")

# Start WebDriver
driver = webdriver.Chrome(options=chrome_options)

try:
    driver.get("https://example.com")
    time.sleep(2)  # wait for page load

    print("Page title:", driver.title)

    # Example: find an element
    element = driver.find_element(By.TAG_NAME, "h1")
    print("H1 text:", element.text)

finally:
    driver.quit()
