import tkinter as tk
from tkinter import messagebox
import requests

API_KEY = "acc0f0ccabdd46edb9f154113260604"

def get_weather():

    city = city_entry.get()

    if city == "":
        messagebox.showerror("Error", "Please enter city name")
        return

    url = (
        f"http://api.weatherapi.com/v1/forecast.json?"
        f"key={API_KEY}&q={city}&days=3&aqi=yes&alerts=yes"
    )

    response = requests.get(url)
    data = response.json()

    if "error" in data:
        messagebox.showerror("Error", data["error"]["message"])
        return

    # feature 1 : location 
    location = data["location"]
    current = data["current"]
    forecast = data["forecast"]["forecastday"]

    # feature 2: Current Weather
    city_name = location["name"]
    country = location["country"]

    temperature = current["temp_c"]
    wind_speed = current["wind_kph"]
    condition = current["condition"]["text"]

    # feature 3:  Today's weather
    today = forecast[0]["day"]

    min_temp = today["mintemp_c"]
    max_temp = today["maxtemp_c"]

    # feature 4: AQI
    air_quality = current["air_quality"]

    # feature 5:  Forecast Text
    forecast_text = ""

    for day in forecast:

        forecast_text += (
            f"\nDate: {day['date']}\n"
            f"Condition: {day['day']['condition']['text']}\n"
            f"Avg Temp: {day['day']['avgtemp_c']} °C\n"
            f"Max Temp: {day['day']['maxtemp_c']} °C\n"
            f"Min Temp: {day['day']['mintemp_c']} °C\n"
            f"Wind Speed: {day['day']['maxwind_kph']} km/h\n"
            f"{'-'*35}\n"
        )

    result = f"""
CITY: {city_name}
COUNTRY: {country}

CURRENT WEATHER
Temperature : {temperature} °C
Min Temp    : {min_temp} °C
Max Temp    : {max_temp} °C
Condition   : {condition}
Wind Speed  : {wind_speed} km/h

AIR QUALITY
PM2.5 : {air_quality.get('pm2_5')}
PM10  : {air_quality.get('pm10')}
CO    : {air_quality.get('co')}
NO2   : {air_quality.get('no2')}

3 DAY FORECAST
{forecast_text}
"""

    output_text.delete(1.0, tk.END)
    output_text.insert(tk.END, result)

root = tk.Tk()
root.title("Weather Prediction App")
root.geometry("700x700")
root.configure(bg="#1e3c72")

title = tk.Label(
    root,
    text="Weather Prediction App",
    font=("Arial", 22, "bold"),
    bg="#1e3c72",
    fg="white"
)

title.pack(pady=20)

city_entry = tk.Entry(
    root,
    font=("Arial", 16),
    width=30
)

city_entry.pack(pady=10)

search_button = tk.Button(
    root,
    text="Get Weather",
    font=("Arial", 14, "bold"),
    bg="#00c6ff",
    fg="white",
    command=get_weather
)

search_button.pack(pady=10)

output_text = tk.Text(
    root,
    height=30,
    width=80,
    font=("Consolas", 11)
)

output_text.pack(pady=20)

root.mainloop()