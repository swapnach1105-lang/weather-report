
import requests

city = input("Enter city name: ")

geo_url = "https://geocoding-api.open-meteo.com/v1/search"

geo_params = {
    "name": city,
    "count": 1,
    "language": "en",
    "format": "json"
}

response = requests.get(geo_url, params=geo_params)
data = response.json()

if "results" in data and data["results"]:

    latitude = data["results"][0]["latitude"]
    longitude = data["results"][0]["longitude"]

    print("\nCity:", city)
    print("Latitude:", latitude)
    print("Longitude:", longitude)

    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
    }

    weather_response = requests.get(weather_url, params=weather_params)
    weather_data = weather_response.json()

    current = weather_data["current"]

    print("\n----- WEATHER REPORT -----")
    print("Temperature:", current["temperature_2m"], "°C")
    print("Humidity:", current["relative_humidity_2m"], "%")
    print("Wind Speed:", current["wind_speed_10m"], "km/h")

else:
    print("City not found")
