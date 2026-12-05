import os
import config

LATITUDE = float(os.environ["LATITUDE"])
LONGITUDE = float(os.environ["LONGITUDE"])

url = "https://archive-api.open-meteo.com/v1/archive"

parameters = {
    "latitude": LATITUDE,
    "longitude": LONGITUDE,
    "start_date": "2026-10-01",
    "end_date": "2026-10-30",
    "daily": [
        "temperature_2m_min",
        "temperature_2m_max",
        "precipitation_sum",
    ],
    "timezone": "America/Cuiaba",
}



print(LATITUDE, LONGITUDE)