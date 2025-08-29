from django import forms
from application1.models import *

class staffForm2(forms.ModelForm):
    class Meta:
        model=staffDetails
        fields='__all__'
        