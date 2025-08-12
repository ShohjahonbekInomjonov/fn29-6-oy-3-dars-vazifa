from django.db import models

# Create your models here.

class Brand(models.Model):
    name = models.CharField(max_length=100, unique=True)
    director = models.CharField(max_length=255)

    def __str__(self) -> str:
        return f"{self.name}"
    

class Color(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self) -> str:
        return f"{self.name}"


class Car(models.Model):
    name = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    price = models.PositiveIntegerField()
    image = models.ImageField(upload_to="images/", null=True, blank=True)
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    color = models.ForeignKey(Color, on_delete=models.CASCADE)

    def __str__(self) -> str:
        return f"{self.name},  ${self.price}"