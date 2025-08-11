import os
import requests
import json
from datetime import datetime
from config import API_KEY, BASE_URL, DEFAULT_CITY, DEFAULT_UNITS


def fetch_weather(city: str = DEFAULT_CITY, units: str = DEFAULT_UNITS) -> dict:
    params = {"q": city, "appid": API_KEY, "units": units}
    response = requests.get(BASE_URL, params=params)
    response.raise_for_status()
    return response.json()


def save_raw_data(data: dict, folder: str = "data"):
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{folder}/weather_{timestamp}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Data saved to {filename}")


if __name__ == "__main__":
    weather_data = fetch_weather()
    save_raw_data(weather_data)
