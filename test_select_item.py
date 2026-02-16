import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


@pytest.fixture
def driver():
    options = Options()
    options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

def test_selected_item(driver):
        driver.get("https://www.globalsqa.com/demo-site/select-dropdown-menu/")
        select_element = driver.find_element(By.XPATH,".//select[contains(.,'Algeria')]")
        sel=Select(select_element)
        sel.select_by_visible_text("Algeria")
        selected_option = sel.first_selected_option.text


        if selected_option=="Algeria":
            print("Test Passed")
            assert True, "Test Passed: Algeria Is Selected"
        else:
            print("Test Failed")
            assert False, "Test Failed: Algeria Not Selected"

        time.sleep(10)
        driver.quit()

