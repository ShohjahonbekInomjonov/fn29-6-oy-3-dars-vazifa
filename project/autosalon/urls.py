from django.urls import path
from .views import index, about, brands, cars

urlpatterns = [
    path('', index, name="index"),
    path('about/', about, name="about"),
    path('brands/', brands, name="brands"),
    path('cars/', cars, name="cars")
]