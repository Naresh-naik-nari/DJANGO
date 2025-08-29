from django.contrib import admin
from application1.models import staff,staffDetails

# Register your models here.
@admin.register(staff)
class staffAdmin(admin.ModelAdmin):
    list_display=["rol_No"]


@admin.register(staffDetails)
class staffDetailesAdmin(admin.ModelAdmin):
    list_display=["name","email","password"]