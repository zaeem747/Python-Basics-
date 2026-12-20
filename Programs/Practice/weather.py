import requests

def get_weather(lat,lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    return requests.get(url).json()['current_weather']

moscow_coords = (55.7558, 37.6173)
weather = get_weather(*moscow_coords)
print(f"Temperature: {weather['temperature']}C, Wind Speed: {weather['windspeed']}km/h")

