from django.db import models

# Create your models here.

class cars(models.Model):
    name=models.CharField(max_length=100)
    price=models.IntegerField()
    features=models.CharField(max_length=1000)
    images=models.ImageField(upload_to='images')