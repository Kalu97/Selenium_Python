from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Edge()
driver.maximize_window()

username="standard_user"
password="secret_sauce"
login_url="https://www.saucedemo.com/"

driver.get(login_url)
username_field= driver.find_element(By.ID,"user-name")
password_field=driver.find_element(By.ID,"password")
username_field.send_keys(username)
password_field.send_keys(password)
login_button=driver.find_element(By.ID,"login-button")
login_button.click()

success_element=driver.find_element(By.CLASS_NAME,"app_logo")
assert success_element.text=="Swag Labs"