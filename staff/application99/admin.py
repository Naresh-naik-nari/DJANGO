from django.contrib import admin
from application99.models import staff

# Register your models here.
class staffAdmin(admin.ModelAdmin):
    list_display=["staff_name","staff_subject","sallary"]
admin.site.register(staff,staffAdmin)
