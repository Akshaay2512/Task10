import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
import time


@pytest.fixture
def setup_driver():
    options = Options()
    driver = webdriver.Chrome(options=options)
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()


def test_invalid_login(setup_driver):
    driver = setup_driver
    driver.find_element(By.ID, "user-name").send_keys("invalid_user")
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2)

    error_msg = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text
    assert "Epic sadface" in error_msg


def test_wrong_homepage_title(setup_driver):
    assert setup_driver.title != "Incorrect Title"
