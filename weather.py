# weather.py
# AI assistance: project structure and guidance from Claude (Anthropic).
# Core logic written by me.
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
	99: "Thunderstorm with heavy hail"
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


def get_forecast(lat, lon):
    """Return current and daily weather for coordinates."""
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max,uv_index_max,sunrise,sunset",
        "timezone": "auto",  # required when you ask for daily variables
    }
    response = requests.get(FORECAST_URL,
                            params=params,
                            timeout=10)

    response.raise_for_status()

    return response.json()

def get_weather_code(code):
    return WEATHER_CODE.get(code. "Unknown")

def describe_weather(forecast):
    current_forecast = forecast["current"]
    current_units = forecast["current_units"]
    code = current_forecast["weather_code"]
    print("Current Conditions")
    print(f"Date: {current_forecast['time']}")
    print(f"{WEATHER_CODE.get(get_weather_code(code), "Unknown")}")
    print(f"Temperature: {current_forecast['temperature_2m']} {current_units['temperature_2m']}")
    print(f"Feels Like: {current_forecast['apparent_temperature']} {current_units['apparent_temperature']}")
    print(f"Relative Humidity: {current_forecast['relative_humidity_2m']} {current_units['relative_humidity_2m']}")
    print(f"Wind: {current_forecast['wind_speed_10m']} {current_units['wind_speed_10m']}")

    print("\nDaily Forecast")
    print("-" * 40)
    daily_cast = forecast["daily"]
    daily_units = forecast["daily_units"]
    for day, high, low, rain in zip(daily_cast["time"], daily_cast["temperature_2m_max"], daily_cast["temperature_2m_min"], daily_cast["precipitation_sum"]):
        print(f"Date: {day}")
        print(f"High: {high} {daily_units['temperature_2m_max']}")
        print(f"Low: {low} {daily_units['temperature_2m_min']}")
        print(f"Rain: {rain} {daily_units['precipitation_sum']}")
        print("-" * 40)
    
# def main():
#     place_name = ""
#     while not place_name:
#         place_name = input("Enter location name: ").strip()

#     try:
#         matches = search_locations(place_name)
#     except requests.RequestException:
#         print("Could not reach weather service. Check your connection and try again.")
#         return

#     if not matches:
#         print("Place not found! Try a different name")
#         return
    
#     print("Location Matches: ")
#     for index, place in enumerate(matches, start=1):
#         parts = (place.get("name"), place.get("admin1"), place.get("country")) 
#         print(f"{index}. {', '.join(p for p in parts if p)}")

#     try:
#         choice = int(input("Select location (enter index number): "))
#     except ValueError:
#         print("Invalid choice. Please enter a number.")
#         return
    
#     if not 1 <= choice <= len(matches):
#         print(f"Please choose a number between 1 and {len(matches)}.")
#         return

#     chosen = matches[choice - 1]

#     try:
#         forecast = get_forecast(chosen["latitude"], chosen["longitude"])
#     except requests.RequestException:
#         print("Could not fetch forecast. Please try again.")
#         return

#     current_forecast = forecast["current"]
#     current_units = forecast["current_units"]
#     current_weather_code = str(current_forecast["weather_code"])
#     print("Current Conditions")
#     print(f"Date: {current_forecast['time']}")
#     print(f"{WEATHER_CODE.get(current_weather_code, "Unknown")}")
#     print(f"Temperature: {current_forecast['temperature_2m']} {current_units['temperature_2m']}")
#     print(f"Feels Like: {current_forecast['apparent_temperature']} {current_units['apparent_temperature']}")
#     print(f"Relative Humidity: {current_forecast['relative_humidity_2m']} {current_units['relative_humidity_2m']}")
#     print(f"Wind: {current_forecast['wind_speed_10m']} {current_units['wind_speed_10m']}")

#     print("Daily Forecast")
#     print("--------------------------------------")
#     daily_cast = forecast["daily"]
#     daily_units = forecast["daily_units"]
#     for day, high, low, rain in zip(daily_cast["time"], daily_cast["temperature_2m_max"], daily_cast["temperature_2m_min"], daily_cast["precipitation_sum"]):
#         print(f"Date: {day}")
#         print(f"High: {high} {daily_units['temperature_2m_max']}")
#         print(f"Low: {low} {daily_units['temperature_2m_min']}")
#         print(f"Rain: {rain} {daily_units['precipitation_sum']}")
#         print("---------------------------------")

# if __name__ == "__main__":
#     main()