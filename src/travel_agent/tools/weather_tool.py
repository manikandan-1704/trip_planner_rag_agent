from langchain_core.tools import tool
import requests

def get_coordinates(destination):

    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": destination,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

    except (requests.exceptions.RequestException, ValueError) as error:
        return {
            "error": f"Unable to connect to location service: {error}"
        }

    if not data.get("results"):
        return None

    location = data["results"][0]

    return {
        "latitude": location["latitude"],
        "longitude": location["longitude"]
    }
def get_weather_data(latitude, longitude):

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "weather_code"
        ],
        "timezone": "auto"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        return data["current"]

    except (requests.exceptions.RequestException, ValueError, KeyError) as error:
        return {
            "error": f"Unable to retrieve weather data: {error}"
        }
def get_weather_description(weather_code):

    weather_codes = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Foggy",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snow",
        73: "Moderate snow",
        75: "Heavy snow",
        80: "Slight rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        95: "Thunderstorm",
        96: "Thunderstorm with hail",
        99: "Heavy thunderstorm with hail"
    }

    return weather_codes.get(weather_code, "Unknown weather condition")

@tool
def get_weather(destination: str) -> dict:
    """
    Get current weather information for a travel destination.

    Args:
        destination: The destination city or location.
    """

    coordinates = get_coordinates(destination)

    if not coordinates:
        return f"Could not find location: {destination}"
    if "error" in coordinates:
        return coordinates["error"]
    weather = get_weather_data(
        coordinates["latitude"],
        coordinates["longitude"]
    )
    if not weather:
        return "Weather information is currently unavailable."

    if "error" in weather:
        return weather["error"]

    description = get_weather_description(
        weather["weather_code"]
    )

    return {
        "destination": destination,
        "temperature": weather["temperature_2m"],
        "feels_like": weather["apparent_temperature"],
        "humidity": weather["relative_humidity_2m"],
        "condition": description,
        "updated_at": weather["time"]
    }

if __name__ == "__main__":

    coordinates = get_coordinates("Ooty")

    weather = get_weather_data(
        coordinates["latitude"],
        coordinates["longitude"]
    )

    print(weather)