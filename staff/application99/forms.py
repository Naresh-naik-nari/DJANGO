from django import forms
from application99.models import staff

class staffForm(forms.ModelForm):
    class Meta:
        model=staff
        fields='__all__'
    
    