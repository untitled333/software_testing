from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()
browser.get("https://www.python.org/")

search_box = browser.find_element(By.ID, "id-search-field")

search_box.clear()
search_box.send_keys("selenium")

go_button = browser.find_element(By.ID, "submit")
go_button.click()

time.sleep(3)
print("Current URL:", browser.current_url)

browser.quit()