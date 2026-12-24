import requests

class Weatherapi:
    def get_coordinates(self, city_name):
        url =  "https://geocoding-api.open-meteo.com/v1/search"
        params =  {
            "name" : city_name,
            "   count" : 1,
            "language" : "en",
            "format" :  "json"
        }
        response = requests.get(url,params=params)
        response.raise_for_status()

        data = response.json()
        if "results" not in data:
            return None

        city = data["results"][0]

        return{
            "city_name" : city["name"],
            "country"  :  city.get("country","unknown"),
            "latitude" : city["latitude"],
            "longitude" : city["longitude"]
        }

    def get_weather(self, longitude, latitude):
        url = "https://api.open-meteo.com/v1/forecast"

        params = {
            "longitude" : longitude,
            "latitude" : latitude,
            "current" : [
                "temperature_2m",
                "relative_humidity_2m",
                "wind_speed_10m",
                "weather_code"
            ],
            "timezone" :  "auto"
        }

        response =  requests.get(url,params=params)
        response.raise_for_status()
        data = response.json()

        return data["current"],data["timezone"]

