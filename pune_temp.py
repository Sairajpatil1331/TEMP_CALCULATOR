# Client Project: Data Processing Script
import requests


def get_real_time_pune_weather():
    # Open-Meteo API URL for Pune (Latitude: 18.5204, Longitude: 73.8567)
    url = "https://api.open-meteo.com/v1/forecast?latitude=18.52&longitude=73.86&current_weather=true"

    try:
        response = requests.get(url)
        data = response.json()

        current_temp = data["current_weather"]["temperature"]
        wind_speed = data["current_weather"]["windspeed"]

        print(f" Real-Time Weather: Pune ")
        print(f"Current Temperature: {current_temp}°C")
        print(f"Wind Speed: {wind_speed} km/h")

        if current_temp > 32:
            print("Status: It's quite hot today, stay hydrated!")
        elif current_temp < 15:
            print("Status: It's pretty chill , stay warm!")
        else:
            print("Status: Weather is pleasant.")

    except Exception as e:
        print(f"Error fetching real-time data: {e}")


get_real_time_pune_weather()
