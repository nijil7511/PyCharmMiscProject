import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

options = Options()

options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://demo.automationtesting.in/Register.html")
driver.maximize_window()
widgets=driver.find_element(By.XPATH,".//a[contains(text(),'Widgets')]")
actions = ActionChains(driver)
actions.move_to_element(widgets).perform()

accordance=driver.find_element(By.XPATH,".//a[contains(text(),'Accordion')]")
actions.click(accordance).perform()


#KEYBOARD ACTIONS

