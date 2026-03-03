from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("http://uitestingplayground.com/textinput")

new_name = driver.find_element(By.CSS_SELECTOR, '#newButtonName')
new_name.send_keys("SkyPro")

button = driver.find_element(By.CSS_SELECTOR, '#updatingButton')
button.click()
print(button.text)

driver.quit()
