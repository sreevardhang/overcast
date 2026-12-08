# weather.py
# AI assistance: project structure and guidance from Claude (Anthropic).
# Core logic written by me.
from datetime import datetime

import requests

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
WEATHER_CODE = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "Light freezing drizzle",
    57: "Dense freezing drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Light freezing rain",
    67: "Heavy freezing rain",
    71: "Slight snowfall",
    73: "Moderate snowfall",
    75: "Heavy snowfall",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    97: "Heavy thunderstorm",
    99: "Thunderstorm with heavy hail",
}

def search_locations(name, count=5):
    """Return a list of matching places, or [] if none found."""
    response = requests.get(GEOCODE_URL, params={
        "name": name,
        "count": count
    },
    timeout=10)

    response.raise_for_status()

    data = response.json()

    return data.get("results", [])


def get_forecast(lat, lon, units="metric"):
    """Return current, hourly, and daily weather for coordinates."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
        "hourly": "temperature_2m,precipitation_probability",
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max,uv_index_max,sunrise,sunset",
        "forecast_days": 7,
        "timezone": "auto",  # required when you ask for daily variables
    }
    if units == "imperial":
        params.update(
            temperature_unit="fahrenheit",
            wind_speed_unit="mph",
            precipitation_unit="inch",
        )
    response = requests.get(FORECAST_URL,
                            params=params,
                            timeout=10)

    response.raise_for_status()

    return response.json()

def get_weather_code(code):
    return WEATHER_CODE.get(code, "Unknown")


def format_time(iso_string):
    """Return a local time string or N/A when the value is missing."""
    return datetime.fromisoformat(iso_string).strftime("%H:%M") if iso_string else "N/A"


def format_date(iso_string):
    """Return a formatted date or N/A when the value is missing."""
    return datetime.fromisoformat(iso_string).strftime("%a, %d %b") if iso_string else "N/A"


def build_daily(forecast):
    """Return one dictionary per forecast day."""
    daily = forecast["daily"]
    return [
        {
            "date": format_date(date),
            "description": get_weather_code(code),
            "high": high,
            "low": low,
            "rain": rain,
            "wind": wind,
            "uv": uv,
            "sunrise": format_time(sunrise),
            "sunset": format_time(sunset),
        }
        for date, code, high, low, rain, wind, uv, sunrise, sunset in zip(
            daily["time"],
            daily["weather_code"],
            daily["temperature_2m_max"],
            daily["temperature_2m_min"],
            daily["precipitation_sum"],
            daily["wind_speed_10m_max"],
            daily["uv_index_max"],
            daily["sunrise"],
            daily["sunset"],
        )
    ]


def build_hourly(forecast, hours=48):
    """Return labels, temperatures, and rain probabilities for the first hours."""
    hourly = forecast["hourly"]
    times = hourly["time"][:hours]
    return {
        "labels": [
            datetime.fromisoformat(time).strftime("%a %H:%M") for time in times
        ],
        "temps": hourly["temperature_2m"][:hours],
        "rain": hourly["precipitation_probability"][:hours],
    }