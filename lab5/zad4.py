import csv
from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Chrome()
browser.get("https://the-internet.herokuapp.com/tables")

table = browser.find_element(By.ID, "table1")

rows = table.find_elements(By.TAG_NAME, "tr")

with open("table_data.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    for row in rows:
        headers = row.find_elements(By.TAG_NAME, "th")
        if headers:
            writer.writerow([h.text for h in headers])
        else:
            cells = row.find_elements(By.TAG_NAME, "td")
            writer.writerow([c.text for c in cells])

print("Data from table saved to table_data.csv")
browser.quit()