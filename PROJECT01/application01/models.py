from django.db import models

# Create your models here.
class customer(models.Model):
    customer_name=models.CharField(max_length=100)
    customer_age=models.IntegerField()
    city=models.CharField(max_length=100)
    
