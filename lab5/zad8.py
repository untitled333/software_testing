from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Chrome()
browser.get("https://www.selenium.dev/")

images = browser.find_elements(By.TAG_NAME, "img")
print(f"Total images found: {len(images)}")

with open("images_urls.txt", mode="w", encoding="utf-8") as file:
    for img in images:
        src = img.get_attribute("src")
        if src:
            file.write(src + "\n")

print("Image URLs saved to images_urls.txt")
browser.quit()