import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.devtools.v142.fed_cm import click_dialog_button

options = Options()

options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://www.facebook.com")
driver.maximize_window()

#Absolute Xpath
#driver.find_element(By.XPATH,"/html/body/div[1]/div[1]/div[1]/div/div/div/div[2]/div/div[1]/form/div[1]/div[1]/input").send_keys("Nijil Venugopal") # tagname & id - tagname#value of id

#Realative Xpath
#driver.find_element(By.XPATH,"//*[@id='email']").send_keys("Nijil Venugopal") # tagname & class name - tagname.value of classname
#driver.find_element(By.XPATH, "//*[@data-testid='royal-login-button']").click()

#OR
#driver.find_element(By.XPATH,"//*[@id='pass' or @placeholder='Test']").send_keys("Nijil Venugopal")

#AND
#driver.find_element(By.XPATH,"//*[@id='pass' and @placeholder='Password']").send_keys("Nijil Venugopal")

#CONTAINS
#driver.find_element(By.XPATH,"*//input[contains(@id,'pass')]").send_keys("Nijil Venugopal")

#Starts With
#driver.find_element(By.XPATH,"*//input[starts-with(@name,'pass')]").send_keys("Nijil Venugopal")

#Text
driver.find_element(By.XPATH,".//a[text()='Forgotten password?']").click()



#Title
title=driver.title
print(title)

#Title Check
act_title=driver.title
expected_title = "Facebook – log in or sign up"

if act_title == expected_title:
    print("Test Pass")
else:
    print("Test Fail")

#time.sleep(10)
#driver.quit()

