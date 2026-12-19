from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()
browser.get("https://quotes.toscrape.com/")

links = browser.find_elements(By.TAG_NAME, "a")
print(f"Total links found: {len(links)}")

target_link = links[1]
target_url = target_link.get_attribute("href")
print("Navigating to URL:", target_url)

browser.get(target_url)
time.sleep(2)

print("New page title:", browser.title)
browser.quit()