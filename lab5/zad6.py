from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()
browser.get("https://www.selenium.dev/selenium/web/web-form.html")

text_input = browser.find_element(By.ID, "my-text-id")
password_input = browser.find_element(By.NAME, "my-password")
textarea = browser.find_element(By.NAME, "my-textarea")

text_input.send_keys("Alex")
password_input.send_keys("MySecretPass123")
textarea.send_keys("Test message for Selenium lab.")

time.sleep(1)
text_input.submit()
time.sleep(2)

message = browser.find_element(By.ID, "message").text
print("Form submission status:", message)

browser.quit()