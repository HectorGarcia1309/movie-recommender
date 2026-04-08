from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()

# 🔥 critical stability flags
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

year = 2025
url = f"https://www.imdb.com/search/title/?title_type=feature&release_date={year}-01-01,{year}-12-31&sort=user_rating,desc&count=50"

driver.get(url)

print("Current URL:", driver.current_url)

movies = WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item h3"))
)

print(f"Found {len(movies)} movies")

for i, movie in enumerate(movies, 1):
    print(f"{i}. {movie.text}")

driver.quit()
