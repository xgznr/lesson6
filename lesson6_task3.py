from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get(
    "https://bonigarcia.dev/selenium-webdriver-java/loading-images.html")
img_load = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "landscape"))
)

img_src = driver.find_element(By.CSS_SELECTOR, "#award")
print(img_load.get_attribute("src"))

driver.quit()
