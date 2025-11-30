import requests

API_KEY = "https://api.open-meteo.com/v1/forecast"

def get_weather(city):
    try:
        # 1. Search city coordinates
        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city}
        ).json()

        if "results" not in geo:
            return None

        lat = geo["results"][0]["latitude"]
        lon = geo["results"][0]["longitude"]
        city_name = geo["results"][0]["name"]

        # 2. Get weather data
        weather = requests.get(
            API_KEY,
            params={
                "latitude": lat,
                "longitude": lon,
                "current_weather": "true"
            }
        ).json()

        return {
            "city": city_name,
            "temp": weather["current_weather"]["temperature"],
            "condition": weather["current_weather"]["weathercode"]
        }

    except:
        return None
