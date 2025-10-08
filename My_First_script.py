from selenium import webdriver

browser = webdriver.Chrome()
browser.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
browser.maximize_window()
tittle=browser.title
print(tittle)
assert "OrangeHRM" in tittle
# assert "OrangeHRMeee" in tittle neg scenrio

