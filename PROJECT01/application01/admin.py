from django.contrib import admin
from application01.models import customer

# Register your models here.
class customerAdmin(admin.ModelAdmin):
    list_display=["customer_name","customer_age","city"]
admin.site.register(customer,customerAdmin)
