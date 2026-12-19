from selenium import webdriver
import time

browser = webdriver.Chrome()

browser.get("https://www.selenium.dev/")

time.sleep(3)

browser.quit()
print("Task is done.")