from selenium import webdriver
from selenium.webdriver.common.by import By
import time

browser = webdriver.Chrome()
browser.get("https://www.selenium.dev/selenium/web/web-form.html")

radio_buttons = browser.find_elements(By.XPATH, "//input[@type='radio']")
print(f"Total radio buttons found: {len(radio_buttons)}")

for index, rb in enumerate(radio_buttons):
    rb_id = rb.get_attribute("id")
    print(f"Button #{index} (id='{rb_id}') - selected: {rb.is_selected()}")

target_radio = radio_buttons[1]
if not target_radio.is_selected():
    target_radio.click()

time.sleep(2)

print(
    f"After click button '{target_radio.get_attribute('id')}' selected:",
    target_radio.is_selected(),
)

browser.quit()