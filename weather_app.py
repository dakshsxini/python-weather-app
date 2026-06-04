import requests

API_KEY = "97c1e4bcfacca3b89abbc94558a98ece"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    """
    Fetches real-time weather data for a given city using the OpenWeatherMap API.

    Args:
        city (str): Name of the city.

    Returns:
        dict: Parsed weather data, or None if the request fails.
    """
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        data = response.json()

        if response.status_code == 200:
            return data
        elif response.status_code == 404:
            print(f"\n  City '{city}' not found. Please check the spelling and try again.")
        elif response.status_code == 401:
            print("\n  Invalid API key. Please check your API key.")
        else:
            print(f"\n  Error {response.status_code}: {data.get('message', 'Something went wrong.')}")

    except requests.exceptions.ConnectionError:
        print("\n  No internet connection. Please check your network and try again.")
    except requests.exceptions.Timeout:
        print("\n  Request timed out. The server took too long to respond.")
    except requests.exceptions.RequestException as e:
        print(f"\n  An unexpected error occurred: {e}")

    return None


def display_weather(data, city):
    """
    Displays weather information in a clean, readable format.

    Args:
        data (dict): Weather data returned from the API.
        city (str): City name entered by the user.
    """
    temp        = data["main"]["temp"]
    feels_like  = data["main"]["feels_like"]
    humidity    = data["main"]["humidity"]
    condition   = data["weather"][0]["description"].capitalize()
    wind_speed  = data["wind"]["speed"]
    country     = data["sys"]["country"]

    print("\n" + "=" * 40)
    print(f"  Weather Report — {city.title()}, {country}")
    print("=" * 40)
    print(f"  Condition    : {condition}")
    print(f"  Temperature  : {temp}°C  (Feels like {feels_like}°C)")
    print(f"  Humidity     : {humidity}%")
    print(f"  Wind Speed   : {wind_speed} m/s")
    print("=" * 40)


def main():
    print("\n  Weather App — Powered by OpenWeatherMap")
