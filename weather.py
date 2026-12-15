import requests
import sqlite3
import csv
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

for date, temp in zip(dates, temps):
    print(date, temp)

with open("weather_data.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Date", "Max Temperature (°C)"])
    for date, max_temp_c in zip(dates, temps):
        writer.writerow([date, max_temp_c])

conn = sqlite3.connect("weather_data.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS weather (
        date TEXT PRIMARY KEY,
        max_temp_c REAL
    )
""")
for date, max_temp_c in zip(dates, temps):
    cursor.execute("INSERT OR REPLACE INTO weather (date, max_temp_c) VALUES (?, ?)", (date, max_temp_c))
conn.commit()
conn.close()
print("Weather data saved to weather_data.csv and weather_data.db") 