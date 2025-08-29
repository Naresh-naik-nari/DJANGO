from django import forms
from application01.models import customer

class FormData(forms.ModelForm):
    class Meta:
        model = customer
        fields = '__all__'

    