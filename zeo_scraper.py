from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd

# Setup Chrome options
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")

# Start Chrome driver
driver = webdriver.Chrome(options=options)

# Load Housing.com Nashik buy page
url = "https://housing.com/in/buy/search?f=eyJjaXR5IjoiTmFzaGlrIn0"
driver.get(url)

# Wait for listings to load
try:
    WebDriverWait(driver, 30).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='searchListingCard']"))
    )
    listings = driver.find_elements(By.CSS_SELECTOR, "[data-testid='searchListingCard']")
    print(f"✅ Found {len(listings)} listings.")
except Exception as e:
    print("❌ Listings did not load in time.")
    driver.save_screenshot("housing_error.png")
    driver.quit()
    exit()

# Extract data
properties = []

for i, listing in enumerate(listings[:10]):
    try:
        title = listing.find_element(By.CSS_SELECTOR, "h2").text
        price = listing.find_element(By.CSS_SELECTOR, "[data-testid='priceSection']").text
        location = listing.find_element(By.CSS_SELECTOR, "[data-testid='listing-location']").text
        specs = listing.find_element(By.CSS_SELECTOR, "[data-testid='BHK-and-sqft']").text

        print(f"[{i+1}] {title} | {price} | {location}")
        properties.append({
            'Title': title,
            'Price': price,
            'Location': location,
            'Details': specs
        })
    except Exception as e:
        print(f"⚠️ Error parsing listing {i+1}: {e}")

driver.quit()

# Save data
df = pd.DataFrame(properties) 
df = pd.read_excel("nashik_apartments.csv")


print("✅ CSV saved as 'nashik_properties_housing.csv'")

