import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    options = Options()
    options.add_experimental_option("detach", False)
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    yield driver
    #driver.quit()


def test_facebook_login_title(driver):
    driver.get("https://www.facebook.com")
    driver.find_element(By.ID, "email").send_keys("Nijil Venugopal")
    driver.find_element(By.ID, "pass").send_keys("123456")
    #driver.find_element(By.NAME, "login").click()
    driver.find_element(By.XPATH, ".//a[contains(.,'Forgotten password?')]").click()

    #time.sleep(5)

    actual_title = driver.title
    expected_title = "Forgotten Password | Can't Log In | Facebook"

    assert actual_title == expected_title, f"Expected {expected_title}, but got {actual_title}"
    print("Test Passed - Title is same")
    time.sleep(10)
    driver.quit()






