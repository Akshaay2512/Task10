import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time


@pytest.fixture
def setup_driver():
    options = Options()
    driver = webdriver.Chrome(options=options)
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()


def test_title_of_homepage(setup_driver):
    assert setup_driver.title == "Swag Labs"


def test_url_of_homepage(setup_driver):
    assert setup_driver.current_url == "https://www.saucedemo.com/"


def test_dashboard_url_after_login(setup_driver):
    driver = setup_driver
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)

    assert driver.current_url == "https://www.saucedemo.com/inventory.html"
