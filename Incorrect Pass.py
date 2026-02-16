from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.chrome.options import Options

options = Options()

def test_login_without_credentials():
    #driver = webdriver.Chrome()
    #driver.maximize_window()

    try:
        # Step 1: Navigate to login page
        options.add_experimental_option("detach", True)
        driver = webdriver.Chrome(options=options)
        driver.get("https://www.amazon.in/ap/signin?openid.pape.max_auth_age=0&openid.return_to=https%3A%2F%2Fwww.amazon.in%2F%3F%26tag%3Dgooghydrabk1-21%26ref%3Dnav_ya_signin%26adgrpid%3D155259813593%26hvpone%3D%26hvptwo%3D%26hvadid%3D674893540034%26hvpos%3D%26hvnetw%3Dg%26hvrand%3D6809893458547028716%26hvqmt%3De%26hvdev%3Dc%26hvdvcmdl%3D%26hvlocint%3D%26hvlocphy%3D9153236%26hvtargid%3Dkwd-64107830%26hydadcr%3D14452_2316413%26gad_source%3D1&openid.identity=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0%2Fidentifier_select&openid.assoc_handle=inflex&openid.mode=checkid_setup&openid.claimed_id=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0%2Fidentifier_select&openid.ns=http%3A%2F%2Fspecs.openid.net%2Fauth%2F2.0")
        driver.maximize_window()

        #time.sleep(2)

        # Step 2: Enter Username
        driver.find_element(By.NAME, "email").send_keys("nijil.mv@gmail.com")

        #Step 3: Click Login Button

        driver.find_element(By.XPATH, ".//input[contains(@type,'submit')]").click()
        #time.sleep(2)
        #Step 3: Click Submit Without Password
        driver.find_element(By.NAME, "password").send_keys("nijil123")

        driver.find_element(By.XPATH, ".//input[contains(@id,'signInSubmit')]").click()

        # Step 3: Validate error message
        error_message = driver.find_element(By.XPATH, ".//div[contains(text(),'Your password is incorrect')]")

        assert error_message.is_displayed(), "Validation message not displayed"

        print("TEST PASSED: Validation displayed for wrong password credentials")

    except Exception as e:
        print("TEST FAILED:", e)

    #finally:
        #driver.quit()

# Run test
test_login_without_credentials()
