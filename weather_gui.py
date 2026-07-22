import tkinter as tk
from tkinter import messagebox
import requests
from datetime import datetime

API_KEY = "bf7d078b7fe238af6eee04d18ae637c3"

def get_weather():
    city = city_entry.get()

    if city == "":
        messagebox.showwarning("Warning", "Please enter a city name")
        return

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        weather = data["weather"][0]["main"]

        if weather == "Clear":
            emoji = "☀️"
        elif weather == "Clouds":
            emoji = "☁️"
        elif weather == "Rain":
            emoji = "🌧️"
        elif weather == "Thunderstorm":
            emoji = "⛈️"
        elif weather == "Snow":
            emoji = "❄️"
        else:
            emoji = "🌍"

        current_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

        result.config(text=f"""
{emoji}  {data['name']}

📅 {current_time}

🌡 Temperature : {data['main']['temp']} °C

🤗 Feels Like : {data['main']['feels_like']} °C

💧 Humidity : {data['main']['humidity']} %

🌬 Wind : {data['wind']['speed']} m/s

🌤 Weather : {data['weather'][0]['description'].title()}

🔵 Pressure : {data['main']['pressure']} hPa
""")

    else:
        messagebox.showerror("Error", "City not found!")

root = tk.Tk()
root.title("Professional Weather App")
root.geometry("500x500")
root.configure(bg="#87CEEB")

title = tk.Label(root,
                 text="🌦 Live Weather App",
                 font=("Arial",20,"bold"),
                 bg="#87CEEB")
title.pack(pady=15)

city_entry = tk.Entry(root,
                      font=("Arial",14),
                      width=25)
city_entry.pack()

tk.Button(root,
          text="Get Weather",
          font=("Arial",12,"bold"),
          bg="blue",
          fg="white",
          command=get_weather).pack(pady=15)

result = tk.Label(root,
                  text="Enter a city name",
                  font=("Arial",12),
                  bg="#87CEEB",
                  justify="left")
result.pack()

root.mainloop()