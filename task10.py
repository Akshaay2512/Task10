from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

def automate_saucedemo():
    # Setup Chrome
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    # Step 1: Open URL
    driver.get("https://www.saucedemo.com/")
    time.sleep(2)

    # Step 2: Login
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)

    # Step 3: Fetch Title
    title = driver.title
    print("Title of Webpage:", title)

    # Step 4: Fetch Current URL
    current_url = driver.current_url
    print("Current URL:", current_url)

    # Step 5: Extract full page content
    page_source = driver.page_source

    with open("Webpage_task_11.txt", "w", encoding="utf-8") as f:
        f.write(page_source)

    print("Page content saved as Webpage_task_11.txt")

    driver.quit()


if __name__ == "__main__":
    automate_saucedemo()
