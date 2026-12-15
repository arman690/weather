import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": -32.93,
    "longitude": 151.78,
    "daily": "temperature_2m_max",
    "timezone": "Australia/Sydney",
}

response = requests.get(url, params=params)
data = response.json()
dates = data["daily"]["time"]
temps = data["daily"]["temperature_2m_max"]

print(dates)
print(temps)
for date, temp in zip(dates, temps):
    print(date, temp)
