import requests

def get_weather(latitude,longitude):
    # Build the API URL with our parameters
     response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m")
     data = response.json()
     return data["current"]["temperature_2m"]

paris_temp = get_weather(48.85, 2.35)
hyd_temp = get_weather(17.3,78.47)

print(f"Paris Temperature : {paris_temp} Celcius")
print(f"Hyderabad Temperature : {hyd_temp} Celcius")