from django.contrib import admin
from application2.models import customers

# Register your models here.
class customersAdmin(admin.ModelAdmin):
    list_display=["customer_name","age","state","city","area"]
admin.site.register(customers,customersAdmin)
