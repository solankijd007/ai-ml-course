"""AI/ML Course - Day 12 Mini Project 12: Live Weather & Currency CLI App.

Week 2 Practice Project:
Fetches live weather data (Open-Meteo API) and live currency conversion rates
(Open ER API) using `requests` with clean error handling and timeouts.
"""

import requests


def get_weather(city: str) -> None:
    """Fetch latitude/longitude for a city, then fetch current weather."""
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    try:
        geo_res = requests.get(geo_url, params={"name": city, "count": 1}, timeout=10)
        geo_res.raise_for_status()
        results = geo_res.json().get("results")
        if not results:
            print(f"City '{city}' not found.")
            return

        location = results[0]
        lat, lon = location["latitude"], location["longitude"]
        resolved_name = f"{location['name']}, {location.get('country', '')}".strip(", ")

        weather_url = "https://api.open-meteo.com/v1/forecast"
        w_res = requests.get(
            weather_url,
            params={"latitude": lat, "longitude": lon, "current_weather": "true"},
            timeout=10,
        )
        w_res.raise_for_status()
        current = w_res.json()["current_weather"]

        print(f"\n--- Live Weather: {resolved_name} ---")
        print(f"Temperature : {current['temperature']} °C")
        print(f"Wind Speed  : {current['windspeed']} km/h")
        print(f"Time (UTC)  : {current['time']}")
    except requests.exceptions.RequestException as err:
        print(f"Weather API error: {err}")


def convert_currency(amount: float, from_curr: str, to_curr: str) -> None:
    """Convert currency using live exchange rates."""
    from_curr = from_curr.upper().strip()
    to_curr = to_curr.upper().strip()
    url = f"https://open.er-api.com/v6/latest/{from_curr}"

    try:
        res = requests.get(url, timeout=10)
        res.raise_for_status()
        data = res.json()
        if data.get("result") != "success":
            print(f"Currency '{from_curr}' not supported.")
            return

        rate = data["rates"].get(to_curr)
        if rate is None:
            print(f"Target currency '{to_curr}' not found.")
            return

        converted = amount * rate
        print(f"\n--- Live Currency Conversion ---")
        print(f"{amount:.2f} {from_curr} = {converted:.2f} {to_curr} (Rate: {rate:.4f})")
    except requests.exceptions.RequestException as err:
        print(f"Currency API error: {err}")


def main() -> None:
    print("===== Live Weather & Currency Utility =====")
    while True:
        print("\n1. Check City Weather")
        print("2. Convert Currency (e.g., USD -> INR)")
        print("3. Exit")
        choice = input("Choose option (1-3): ").strip()

        if choice == "1":
            city = input("Enter city name: ").strip()
            if city:
                get_weather(city)
        elif choice == "2":
            try:
                amount = float(input("Enter amount: "))
            except ValueError:
                print("Please enter a valid number.")
                continue
            from_curr = input("From currency (e.g., USD): ")
            to_curr = input("To currency (e.g., INR): ")
            convert_currency(amount, from_curr, to_curr)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1-3.")


if __name__ == "__main__":
    main()
