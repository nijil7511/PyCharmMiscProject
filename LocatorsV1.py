import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()

options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://www.facebook.com")
driver.maximize_window()

#driver.find_element(By.CSS_SELECTOR,"input#email").send_keys("Nijil Venugopal") # tagname & id - tagname#value of id
#driver.find_element(By.CSS_SELECTOR,"input.inputtext").send_keys("Nijil Venugopal") # tagname & class name - tagname.value of classname
#driver.find_element(By.CSS_SELECTOR,"input[placeholder=Password]").send_keys("12345") # tagname and attribute - tagname[attribute=value]
#driver.find_element(By.CSS_SELECTOR,"input.inputtext[placeholder=Password]").send_keys("12345") # tagname,class and attribute - tagname.class value[attribute=value]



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

