from django.db import models

# Create your models here.
class staff(models.Model):
    staff_name=models.CharField(max_length=200)
    staff_subject=models.CharField(max_length=50)
    sallary=models.IntegerField()
