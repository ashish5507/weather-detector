from django.shortcuts import render
import json
import urllib.request
import os
from dotenv import load_dotenv
import urllib.parse
load_dotenv()
# Create your views here.

def index(request):
    city = ''
    dic = {}
    if(request.method == 'POST'):
        city = request.POST['city']
        city = city.strip()
        city_encoded = urllib.parse.quote(city)
        api = str(os.getenv('API_KEY'))
        res = urllib.request.urlopen('http://api.openweathermap.org/geo/1.0/direct?q='+city_encoded+'&appid='+api).read()
        json_coordinates = json.loads(res)

        if not json_coordinates:
            dic = {
                "error": "coordinates not found, try another city"
            }
        else:
            city_data = json_coordinates[0]
            lat = str(city_data['lat'])
            lon = str(city_data['lon'])
            con = str(city_data['country'])

            res2 = urllib.request.urlopen('https://api.openweathermap.org/data/2.5/weather?lat='+lat+'&lon='+lon+'&appid='+api).read()
            json_weather = json.loads(res2)
            weather_desc = str(json_weather['weather'][0]['description'])
            temp = str(json_weather['main']['temp'])
            humidity = str(json_weather['main']['humidity'])
            pressure = str(json_weather['main']['pressure'])

            dic = {
                "lat":lat,
                "lon":lon,
                "city":city,
                "weather":weather_desc,
                "temp":temp,
                "humidity":humidity,
                "pressure":pressure,
                "con":con
            }

    return render(request,'index.html',dic)