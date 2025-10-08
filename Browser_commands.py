import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Edge()
driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
driver.maximize_window()
time.sleep(5)
driver.find_element(By.CLASS_NAME,"orangehrm-login-forgot").click()
time.sleep(5)
driver.back()
time.sleep(5)
driver.forward()
time.sleep(5)