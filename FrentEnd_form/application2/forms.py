from django import forms
from application2.models import customers

class customerForm(forms.ModelForm):  
    class Meta:
        model = customers
        fields = '__all__'
