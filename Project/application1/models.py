from django.db import models

# Create your models here.
    
class staff(models.Model):
    rol_No = models.CharField(max_length=20, null=True, blank=True)
    
    def __str__(self):
        return str(self.rol_No) if self.rol_No else "No Roll Number"
    
class staffDetails(models.Model):
    value = models.OneToOneField(staff, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    password = models.CharField(max_length=50)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    
    def __str__(self):
        return self.name
