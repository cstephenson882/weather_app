
# import requests
from django.shortcuts import render
# import render module from django
import requests
import json


def get_weather(city):
    base_url = f"https://api.openweathermap.org/data/2.5/weather?"
    api_key = "2915a8090c091551e703aec7b03f0f1b"
    paramerters = {
        "appid": api_key,
        "q": city,
        "units": "metric",
    }
    response = requests.get(base_url, params=paramerters)
    if response.status_code != 200:
        return None
    data = response.json()
    return data




def home(request):
    city = request.GET.get('city', 'London')
    data = get_weather(city)
    if data is not None:
        context = {
            'city': data['name'],
            'country': data['sys']['country'],
            
            'weather': data['weather'][0]['main'],
            'description': data['weather'][0]['description'],
            'icon': data['weather'][0]['icon'],
            'feels_like': data['main']['feels_like'],
            'pressure': data['main']['pressure'],
            'humidity': data['main']['humidity'],
            'temperature': round(data['main']['temp'],1),
            'wind_speed': data['wind']['speed'],
            
        }
        # print(json.dumps(data, indent=4))
        return render(request, 'index.html', context)
    return render(request, 'index.html')

