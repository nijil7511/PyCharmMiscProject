import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()

options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://www.facebook.com")
driver.maximize_window()
driver.find_element(By.ID, "email").send_keys("Nijil Venugopal") #ID
driver.find_element(By.ID, "pass").send_keys("123456")
driver.find_element(By.NAME, "login").click() #Name

#driver.find_element(By.LINK_TEXT, "Forgotten password?").click() #LinkText
#driver.find_element(By.PARTIAL_LINK_TEXT, "password?").click() #Partial Link Text

#links=driver.find_elements(By.TAG_NAME, "a") # No Of Links
#print(len(links))

#title = driver.title
#print(title)

act_title=driver.title
expected_title = "Facebook"

if act_title == expected_title:
    print("Test Pass")
else:
    print("Test Fail")

time.sleep(10)
driver.quit()

