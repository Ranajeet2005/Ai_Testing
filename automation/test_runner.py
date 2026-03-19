from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def run_test():
    driver = webdriver.Chrome()

    driver.get("https://example.com")

    start_time = time.time()

    # Example interaction
    elements = driver.find_elements(By.TAG_NAME, "a")
    element_count = len(elements)

    time.sleep(2)

    load_time = time.time() - start_time

    current_url = driver.current_url

    driver.quit()

    # Return collected data
    return [load_time, element_count]