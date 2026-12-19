"""Day 12 — API Requests using `requests`: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""
import requests

# 1. Basic GET request & status_code + .json()
# TODO: Fetch https://open.er-api.com/v6/latest/USD with timeout=10
# Print status_code and INR exchange rate
response = requests.get("https://open.er-api.com/v6/latest/USD", timeout=10)
print(response.status_code)
print(response.json().get("rates", {}).get("INR"))

# 2. GET with query `params={...}`
# TODO: Fetch https://geocoding-api.open-meteo.com/v1/search with params={"name": "Surat", "count": 1}
# Print city name, latitude, and longitude
response = requests.get("https://geocoding-api.open-meteo.com/v1/search", params={"name": "Surat", "count": 1}, timeout=10)
data = response.json()
if data.get("results"):
    city = data["results"][0]
    print(f"City: {city['name']}")
    print(f"Latitude: {city['latitude']}")
    print(f"Longitude: {city['longitude']}")

# 3. POST request with `json={...}` payload
# TODO: Send a POST request to https://jsonplaceholder.typicode.com/posts with a dict payload
# Print response status_code (201) and returned JSON
response = requests.post("https://jsonplaceholder.typicode.com/posts", json={"title": "foo", "body": "bar", "userId": 1}, timeout=10)
print(response.status_code)
print(response.json())


# 4. Error handling with raise_for_status() and RequestException
# TODO: Request an invalid URL (e.g., https://jsonplaceholder.typicode.com/posts/99999999)
# Call response.raise_for_status() inside try/except requests.exceptions.RequestException
try:
    response = requests.get("https://jsonplaceholder.typicode.com/posts/99999999", timeout=10)
    response.raise_for_status()
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")


# 5. Simulated Auth Headers (LLM API Pattern)
# TODO: Build a `headers` dict with "Authorization": "Bearer test_key" and "Content-Type": "application/json"
# Pass it to https://httpbin.org/headers (or print how headers look)
headers = {
    "Authorization": "Bearer test_key",
    "Content-Type": "application/json"
}
print(headers)
response = requests.get("https://httpbin.org/headers", headers=headers, timeout=10)
print(response.json())
print(response.json().get("headers", {}))

