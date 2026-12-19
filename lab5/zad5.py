from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()
browser.get("https://the-internet.herokuapp.com/dropdown")

dropdown = browser.find_element(By.XPATH, "//select[@id='dropdown']")
dropdown.click()
time.sleep(1)

option = browser.find_element(By.XPATH, "//select[@id='dropdown']/option[@value='2']")
option.click()
time.sleep(2)

print("Option selected:", option.is_selected(), "| Text:", option.text)

browser.quit()