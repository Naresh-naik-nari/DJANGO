from django.contrib import admin
from application1.models import products 

# Register your models here.
class productsAdmin(admin.ModelAdmin):
    list_display=["product_name","price","rating"]
admin.site.register(products,productsAdmin)
