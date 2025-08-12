from django.shortcuts import render
from django.http import HttpResponse
from .models import Car, Brand

# Create your views here.

def index(request):
    cars = Car.objects.all()
    text = ""
    for car in cars:
        text += f'''<p style="font-size: 24pt; text-align: center;">{car.brand}&nbsp;{car.name} 
        <br>&nbsp;&nbsp;&nbsp;Owner: {car.brand.director}<br>&nbsp;&nbsp;&nbsp;Year:&nbsp;{car.year} 
        <br>&nbsp;&nbsp;&nbsp;Color:&nbsp;{car.color.name}<br>&nbsp;&nbsp;&nbsp;Price:&nbsp;${car.price}
        <br>&nbsp;&nbsp;&nbsp; <img src="{car.image.url}" alt="{car.image.url}" height="200px"></p><br>'''
    return HttpResponse(text, content_type='text/html')


def brands(request):
    brands = Brand.objects.all()
    text = ""
    for brand in brands:
        text += f'''<p style="font-size: 24pt; text-align: center;">
        {brand.name}<br>
        </p><br>'''
    return HttpResponse(text)


def cars(request):
    cars = Car.objects.all()
    text = ""
    for car in cars:
        text += f'''<p style="font-size: 24pt; text-align: center;">
        {car.name}<br>
        </p><br>'''
    return HttpResponse(text)

def about(request):
    return HttpResponse("<h1>Hayrlar</h1>")