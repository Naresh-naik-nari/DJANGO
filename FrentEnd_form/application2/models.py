from django.db import models

# Create your models here.
class customers(models.Model):
    customer_name=models.CharField(max_length=200)
    age=models.IntegerField()
    state=models.CharField(max_length=200)
    city=models.CharField(max_length=200)
    area=models.CharField(max_length=200)
    pincode=models.IntegerField()
    
