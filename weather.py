import requests
def fetch(city_name,code,country_code):
    api="Your_Api_Key"
    #city_name=input("Enter the city name: ")
    #code=input("Enter the city code: ")
    #country_code=input("Enter thr country code: ")
    url2=f"http://api.openweathermap.org/geo/1.0/direct?q={city_name},{code},{country_code}&appid={api}"
    response=requests.get(url2)
    data2=response.json()
    #print(data2)
    lat=data2[0]["lat"]

    lon=data2[0]["lon"]
    url=f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api}&units=metric"
    responce=requests.get(url)
    data=responce.json()
    temp=data["main"]["temp"]
    humidity=data["main"]["humidity"]
    wind_speed=data["wind"]["speed"]
    weather=data["weather"][0]["description"]
    return temp,humidity,wind_speed,weather

city_name=input("Enter the city name: ")
code=input("Enter the city code: ")
country_code=input("Enter thr country code: ")

result=fetch(city_name,code,country_code)
if result:
    temp,humidity,wind_speed,weather=result
    print(f"Wheather of {city_name}")
    print(f"Tempreature {temp}")
    print(f"Humidity {humidity}")
    print(f"Wind speed {wind_speed}")
    print(f"Weather {weather}")
else:
    print("City not found")