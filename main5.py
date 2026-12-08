
import requests
from collections import defaultdict

API_KEY = "1679a790c2d175f2e31aa442e3cb5051"

BASE_URL = "https://api.openweathermap.org/data/2.5"


def get_weather(city):

    url = BASE_URL + "/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    data = response.json()

    if response.status_code != 200:
        print("Error:", data.get("message"))
        return

    print("\n===== CURRENT WEATHER =====")
    print("City:", data["name"])
    print("Temperature:", data["main"]["temp"], "°C")
    print("Feels Like:", data["main"]["feels_like"], "°C")
    print("Humidity:", data["main"]["humidity"], "%")
    print("Pressure:", data["main"]["pressure"], "hPa")
    print("Weather:", data["weather"][0]["description"])
    print("Wind Speed:", data["wind"]["speed"], "m/s")


def get_forecast(city):

    url = BASE_URL + "/forecast"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    data = response.json()

    if response.status_code != 200:
        print("Forecast error:", data.get("message"))
        return

    print("\n===== 5 DAY FORECAST =====")

    daily = defaultdict(list)

    for item in data["list"]:
        date = item["dt_txt"].split(" ")[0]
        daily[date].append(item)

    count = 0

    for date, records in daily.items():

        if count == 5:
            break

        temps = [r["main"]["temp"] for r in records]

        print("\nDate:", date)
        print("Minimum:", min(temps), "°C")
        print("Maximum:", max(temps), "°C")
        print("Weather:", records[0]["weather"][0]["description"])

        count += 1


def main():

    print("==============================")
    print("       WEATHER APPLICATION")
    print("==============================")

    while True:

        city = input("\nEnter City Name: ").strip()

        if not city:
            print("Enter a valid city name!")
            continue

        try:
            get_weather(city)
            get_forecast(city)

        except requests.exceptions.RequestException:
            print("Network error! Check your internet.")

        choice = input("\nCheck another city? (yes/no): ").lower()

        if choice != "yes":
            print("Thank you for using Weather App!")
            break


if __name__ == "__main__":
    main()

