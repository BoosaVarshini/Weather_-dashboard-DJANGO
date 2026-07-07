from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
import requests
from django.shortcuts import render


def weather_api(request):
    api_key = "0ec0624dc9c842548b0104536261206"


    response = requests.get(
        f"http://api.weatherapi.com/v1/current.json?key={api_key}&q=Hyderabad&aqi=no"
    )


    weather = response.json()


    return render(request, "weather.html", {"weather": weather})
