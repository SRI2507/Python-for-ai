import requests
import json
# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()
with open("output.json", "w", encoding="utf-8") as file:
    json.dump(response.json(), file , indent=4)
#print(data)

temperature = data['current']['temperature_2m']
print(temperature)