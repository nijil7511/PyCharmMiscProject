import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

@pytest.fixture
def driver():

    options = Options()
    options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=options)
    yield driver

def test_selected_item(driver):
    driver.get("https://demo.automationtesting.in/Register.html")
    driver.maximize_window()
    select_ele = driver.find_element(By.ID, "Skills")
    sel = Select(select_ele)
    sel.select_by_index(4)

    sel_option = sel.first_selected_option

    if sel_option.text == "Android":
        print("Android Selected")
        assert True
        print("Test Passed")
    else:
        print("Android Not Selected")
        assert False
        print("Test Failed")
    time.sleep(5)
    driver.quit()



