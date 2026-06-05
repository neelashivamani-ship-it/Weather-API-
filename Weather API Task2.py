# Weather API

import tkinter as tk
from tkinter import messagebox
import requests

# Replace with your OpenWeatherMap API Key
API_KEY = "598be81f6fd78e8103df8b95bcd77a48"

def get_weather():
    city = city_entry.get()

    if city == "":
        messagebox.showerror("Error", "Please enter a city name!")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            messagebox.showerror("Error", "City not found!")
            
        if str(data.get("cod")) != "200":
            messagebox.showerror("Error", data.get("message", "Unknown error"))
            return
        

        city_name = data["name"]
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]

        result_label.config(
            text=f"City: {city_name}\n"
                 f"Temperature: {temperature} °C\n"
                 f"Humidity: {humidity}%\n"
                 f"Weather: {description.title()}"
        )

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong!\n{e}")

# GUI Window
root = tk.Tk()
root.title("Weather App")
root.geometry("400x300")
root.resizable(False, False)

# Heading
title_label = tk.Label(
    root,
    text="Weather Application",
    font=("Arial", 16, "bold")
)
title_label.pack(pady=10)

# City Input
city_label = tk.Label(root, text="Enter City Name:")
city_label.pack()

city_entry = tk.Entry(root, width=30, font=("Arial", 12))
city_entry.pack(pady=5)

# Search Button
search_button = tk.Button(
    root,
    text="Search",
    command=get_weather,
    font=("Arial", 12)
)
search_button.pack(pady=10)

# Result Label
result_label = tk.Label(
    root,
    text="Weather details will appear here",
    font=("Arial", 11),
    justify="left"
)
result_label.pack(pady=20)

root.mainloop()





       
