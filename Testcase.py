from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_login_without_credentials():
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        # Step 1: Navigate to login page
        driver.get("https://www.facebook.com/")
        time.sleep(2)

        # Step 2: Click Login without entering data
        driver.find_element(By.NAME, "login").click()
        time.sleep(2)

        # Step 3: Validate error message
        error_message = driver.find_element(
            By.XPATH, "//div[contains(text(),'email address or mobile number')]"
        )

        assert error_message.is_displayed(), "Validation message not displayed"

        print("TEST PASSED: Validation displayed for empty credentials")

    except Exception as e:
        print("TEST FAILED:", e)

    finally:
        driver.quit()

# Run test
test_login_without_credentials()
