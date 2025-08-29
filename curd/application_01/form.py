from .models import user
from django import forms
from rest_framework import serializers

class userFrom(forms.ModelForm):
    class Meta:
        model=user
        fields=['name','email','password']
    
    