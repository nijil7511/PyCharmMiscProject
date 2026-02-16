import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

options = Options()

options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
#driver.get("https://demo.automationtesting.in/Alerts.html")
driver.get("https://demo.automationtesting.in/Windows.html")
driver.maximize_window()
#Accept Alert
#driver.find_element(By.XPATH,".//input[@placeholder='Email id for Sign Up']").send_keys("nijil.mv@gmail.com")
#driver.find_element(By.XPATH,".//button[contains(.,'click the button to display an  alert box:')]").click() #Name
#time.sleep(5)
#driver.switch_to.alert.accept()

#Confirm Alert
#driver.find_element(By.XPATH,".//a[contains(.,'Alert with OK & Cancel')]").click()
#driver.find_element(By.XPATH,".//button[contains(.,'click the button to display a confirm box')]").click() #Name
#time.sleep(5)
#driver.switch_to.alert.dismiss()
#time.sleep(2)
#driver.quit()

#Content Alert
#driver.find_element(By.XPATH,".//a[contains(.,'Alert with Textbox ')]").click()
#driver.find_element(By.XPATH,".//button[contains(.,'click the button to demonstrate the prompt box ')]").click()
#time.sleep(5)
#text = driver.switch_to.alert.text
#print(text)
#driver.switch_to.alert.send_keys("Nijil MV")
#time.sleep(10)
#driver.quit()

#Window Handling and Tab Switching
parent=driver.current_window_handle
print(parent)
driver.find_element(By.XPATH,".//button[starts-with(text(),'    click   ')]").click()
windows=driver.window_handles
for win in windows:
    if win != parent:
        driver.switch_to.window(win)
time.sleep(5)
driver.find_element(By.XPATH, ".//span[contains(text(),'Downloads')]").click()
#WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.XPATH,"//span[contains(text(),'Downloads')]"))).click()

























































































































































































































































































































































