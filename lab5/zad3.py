from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()
browser.get("https://the-internet.herokuapp.com/login")

username_input = browser.find_element(By.ID, "username")
password_input = browser.find_element(By.ID, "password")

username_input.send_keys("tomsmith")
password_input.send_keys("SuperSecretPassword!")

login_button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
login_button.click()

time.sleep(2)

flash_message = browser.find_element(By.ID, "flash").text
print("Result of login:", flash_message.strip())

browser.quit()