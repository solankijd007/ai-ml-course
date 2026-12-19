"""Day 12 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""
import requests

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Fetch Public User Data (GET)
# Fetch `https://jsonplaceholder.typicode.com/users/1` using `requests.get(..., timeout=10)`.
# Print the user's `name`, `email`, and `company["name"]`.
print("--- Exercise 1: Fetch User Profile ---")
# TODO: Write your code below
response = requests.get("https://jsonplaceholder.typicode.com/users/1", timeout=10)
if response.status_code == 200:
    user_data = response.json()
    name = user_data.get("name")
    email = user_data.get("email")
    company_name = user_data.get("company", {}).get("name")
    print(f"Name: {name}")
    print(f"Email: {email}")
    print(f"Company: {company_name}")




# Exercise 2: USD to INR / EUR / GBP Converter
# Fetch `https://open.er-api.com/v6/latest/USD`.
# Given `usd_amount = 100`, calculate and print its value in INR, EUR, and GBP.
print("\n--- Exercise 2: Multi-Currency Converter ---")
usd_amount = 100
# TODO: Write your code below
response = requests.get("https://open.er-api.com/v6/latest/USD", timeout=10)
if response.status_code == 200:
    exchange_rates = response.json().get("rates", {})
    print(f"INR: {usd_amount * exchange_rates.get('INR', 0)}")
    print(f"EUR: {usd_amount * exchange_rates.get('EUR', 0)}")
    print(f"GBP: {usd_amount * exchange_rates.get('GBP', 0)}")

# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Filter Posts by User ID (GET + params + list comprehension)
# Fetch `https://jsonplaceholder.typicode.com/posts` with `params={"userId": 1}`.
# Print total posts returned and a list of the first 3 post titles.
print("\n--- Exercise 3: Filter API Posts ---")
# TODO: Write your code below
response = requests.get("https://jsonplaceholder.typicode.com/posts", params={"userId": 1}, timeout=10)
if response.status_code == 200:
    posts = response.json()
    print(f"Total posts: {len(posts)}")
    print("First 3 post titles:")
    for post in posts[:3]:
        print(f" - {post['title']}")


# Exercise 4: Weather Function for Multiple Cities
# Write a function `fetch_temp(city: str) -> float | None` using Open-Meteo APIs:
#   1. Geocoding: https://geocoding-api.open-meteo.com/v1/search?name=<city>&count=1
#   2. Forecast: https://api.open-meteo.com/v1/forecast?latitude=...&longitude=...&current_weather=true
# Call it for ["Ahmedabad", "Mumbai", "Delhi"] and print each city's temperature!
print("\n--- Exercise 4: Multi-City Temperature ---")
# TODO: Write your code below
def fetch_temp(city: str) -> float | None:
    try:
        # Step 1: Geocoding
        geo_response = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1", timeout=10)
        geo_response.raise_for_status()
        geo_data = geo_response.json()
        if not geo_data.get("results"):
            print(f"No geocoding results for {city}.")
            return None
        latitude = geo_data["results"][0]["latitude"]
        longitude = geo_data["results"][0]["longitude"]

        # Step 2: Forecast
        forecast_response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true", timeout=10)
        forecast_response.raise_for_status()
        forecast_data = forecast_response.json()
        return forecast_data.get("current_weather", {}).get("temperature")
    except requests.RequestException as e:
        print(f"Error fetching temperature for {city}: {e}")
        return None

cities = ["Ahmedabad", "Mumbai", "Delhi"]
for city in cities:
    temp = fetch_temp(city)
    if temp is not None:
        print(f"Current temperature in {city}: {temp}°C")
    else:
        print(f"Could not fetch temperature for {city}.")


# Exercise 5: Safe API Wrapper with Error Handling
# Write a function `safe_get_json(url: str) -> dict | list | None` that:
#   - Sends `requests.get(url, timeout=5)`
#   - Calls `raise_for_status()`
#   - Returns `.json()` on success, or prints an error and returns `None` on RequestException.
# Test with a valid URL AND a 404 URL (`https://jsonplaceholder.typicode.com/posts/999999`).
print("\n--- Exercise 5: Safe API Wrapper ---")
# TODO: Write your code below
def safe_get_json(url: str) -> dict | list | None:
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching data from {url}: {e}")
        return None


