from urllib import response
import requests
import json

API_key = "e74e62fb34bea9c6875f9e175b36e0b7"
url = "https://api.openweathermap.org/geo/1.0/direct"
#language_code = "en: English \n nl: Dutch \n fr: French \n hi: Hindi \n "

def get_weather_details():
    city = input("Enter name of a city: ")
    #lang = input (f"Enter a languae of your choice, you can use the following language code: {language_code}")
    params = {'q': city, 'appid': API_key}
    response = requests.get(url, params=params)
    data = response.json()
    #we will check if data is empty or has some valyes
    if data:
        city_weather = data[0]
        for key, value in city_weather.items():
            print(f"{key}: {value}")
    else:
        print("City not found, please check your input")
   


get_weather_details()
