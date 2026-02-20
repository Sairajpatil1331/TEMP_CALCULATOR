# Client Project: Data Processing Script
import requests


def get_dynamic_weather():
    print("--- 🌍 Global Real-Time Weather Monitor ---")

    cities_to_check = []
    while True:
        city = input(
            "Enter a city name (after entering city type 'done' to finish): "
        ).strip()
        if city.lower() == "done":
            break
        if city:
            cities_to_check.append(city)

    if not cities_to_check:
        print("No cities entered. Exiting program.")
        return

    print("\nFetching real-time data from satellites...\n")

    for city in cities_to_check:
        # Converts City Name to Coordinates (using Geocoding)
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

        try:
            geo_response = requests.get(geo_url).json()

            # Checks if the API actually found the city
            if "results" not in geo_response:
                print(f"❌ Could not find location data for '{city}'.")
                print("-" * 30)
                continue

            lat = geo_response["results"][0]["latitude"]
            lon = geo_response["results"][0]["longitude"]
            country = geo_response["results"][0].get("country", "Unknown")

            weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
            weather_data = requests.get(weather_url).json()

            temp = weather_data["current_weather"]["temperature"]
            wind = weather_data["current_weather"]["windspeed"]

            print(f"📍 Location: {city.title()}, {country}")
            print(f"   🌡️ Temperature: {temp}°C")
            print(f"   💨 Wind Speed: {wind} km/h")

            if temp > 30:
                print("   ⚠️ Status: Hot")
            elif temp < 15:
                print("   ❄️ Status: Cold")
            else:
                print("   ✅ Status: Moderate")
            print("-" * 30)

        except Exception as e:
            print(f"❌ Error processing '{city}': {e}")
            print("-" * 30)


get_dynamic_weather()
