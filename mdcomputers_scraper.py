from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import argparse
import csv
import time

# Parse command-line argument
parser = argparse.ArgumentParser()
parser.add_argument("--search", default="external harddrive")
args = parser.parse_args()

search_query = args.search.replace(" ", "+")

url = f"https://mdcomputers.in/?route=product/search&search={search_query}"

# Chrome options
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

print("Opening website...")
driver.get(url)

# Wait until page loads
WebDriverWait(driver, 20).until(
    EC.presence_of_element_located((By.TAG_NAME, "body"))
)

# Give JavaScript time to render products
time.sleep(5)

# Product cards
products = driver.find_elements(By.CSS_SELECTOR, ".product-wrapper")

print(f"Found {len(products)} product cards")

rows = []

for product in products:

    # Product Name
    try:
        name = product.find_element(
            By.CSS_SELECTOR,
            "h3.product-entities-title a"
        ).text.strip()
    except:
        name = ""

    # Price
    try:
        price = product.find_element(
            By.CSS_SELECTOR,
            "span.price"
        ).text.strip()
    except:
        price = ""

    # Product Link
    try:
        link = product.find_element(
            By.CSS_SELECTOR,
            "h3.product-entities-title a"
        ).get_attribute("href")
    except:
        link = ""

    if name:
        rows.append([name, price, link])

driver.quit()

# Save CSV
with open("products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Product", "Price", "Link"])
    writer.writerows(rows)

print(f"\nSaved {len(rows)} products to products.csv")