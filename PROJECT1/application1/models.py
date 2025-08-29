from django.db import models

class student(models.Model):
    name=models.CharField(max_length=50)
    pin=models.IntegerField()
    city=models.CharField(max_length=30)
    