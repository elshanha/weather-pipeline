import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
DB_PASS = os.getenv("DB_PASS")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

DEFAULT_CITY = "Baku"
DEFAULT_UNITS = "metric"
