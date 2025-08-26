from urllib import response
import requests
import json

API_KEY = "2dfda7b82d47488f9f4235325252408"
CITY_URL = "http://api.weatherapi.com/v1/current.json"
FORECAST_URL = "https://api.weatherapi.com/v1/forecast.json"
WELCOME_MESSAGE = """How would you like to know weather?
1. City
2. Zip Code
Enter your choice (default 1): """

def pretty_json(data, level=0):
    space = " " * 3 * level
    for key, value in data.items():
        if type(value) == dict:
            print(f'{space}- {key}: ')
            pretty_json(value, level+1)
        elif type(value) == list:
            print(f'{space}- {key}: ')
            for i in value:
                pretty_json(i, level+1)
        else:
            print(f'{space}- {key}: {value}')

def get_weather_forecast_by_days(city, days):
    params = {'q': city, 'days': days, 'key': API_KEY}
    response = requests.get(FORECAST_URL, params = params)
    data = response.json()
    pretty_json(data)
    # print(data["forecast"]["forecastday"][0]["date"])


def get_weather_by_city(city):
    params = {'q': city, 'key': API_KEY}
    response = requests.get(CITY_URL, params = params)
    data = response.json()
    print(type(data))
    print(f'Here is your country: {data["location"]["country"]}')
    print(f'The localtime here is: {data["location"]["localtime"]}')
    print(f'Current temperature is: {data["current"]["temp_c"]} degree celsius')
    print(f'Current temprature is {data["current"]["temp_f"]} degree Fahrenheit')
    print(f'The wind is awesomely blowing at {data["current"]["wind_kph"]} kph')
    print(f'Humidity: {data["current"]["humidity"]}%')
    print(f'UV Index is: {data["current"]["uv"]}, PLEASE DO NOT FORGET TO CARRY YOUR SUNSCNREEN')



def main():
    print("Welcome to weather app\n")
    parameter = input(WELCOME_MESSAGE)
    # ternary operator for if else parameter
    # p = condition ? true value : false value 
    parameter = 1 if parameter == '' else int(parameter)
    if parameter == 1:
        city = input("Enter name of any city: ")
        get_weather_by_city(city)
        get_weather_forecast_by_days(city, 1)
    elif parameter == 2:
        zip = input("enter zip code of the place you would like to see weather details for: ")
        print("we cannot tell weather by Zip")
    else:
        print("Invalid input")
        exit()

if __name__ == "__main__":
    main()
