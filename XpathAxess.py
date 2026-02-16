from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()

options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://money.rediff.com/gainers")
driver.maximize_window()

#Parent
#text_msg=driver.find_element(By.XPATH,".//a[text()='Advent Hotels Intl.']//ancestor::tr//parent::td").text
#print(text_msg)

driver.find_element(By.XPATH,".//a[text()='Paragon Finance']").click()



#Child
#child=driver.find_elements(By.XPATH,".//a[text()='Advent Hotels Intl.']//ancestor::tr//parent::td")
#print(len(child))