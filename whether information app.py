import requests

city = input("Enter city name: ")

# Find the city's latitude and longitude
url = "https://geocoding-api.open-meteo.com/v1/search"

response = requests.get(
    url,
    params={"name": city, "count": 1}
)

data = response.json()

if "results" not in data:
    print("City not found!")

else:
    place = data["results"][0]

    latitude = place["latitude"]
    longitude = place["longitude"]

    # Get current weather
    url = "https://api.open-meteo.com/v1/forecast"

    response = requests.get(
        url,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,weather_code"
        }
    )

    weather = response.json()["current"]

    print("City:", place["name"])
    print("Temperature:", weather["temperature_2m"], "°C")
    print("Humidity:", weather["relative_humidity_2m"], "%")
    print("Weather code:", weather["weather_code"])
