from django import forms
from application1.models import *

class staffForm1(forms.ModelForm):
    class Meta:
        model=staff
        fields='__all__'
        