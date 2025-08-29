from django.contrib import admin
from application1.models import student

class studentADMIN(admin.ModelAdmin):
    list_display=['name','pin','city']
admin.site.register(student,studentADMIN)

# Register your models here.
