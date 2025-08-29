from application1.models import student
from django import forms

class studentData(forms.ModelForm):
    class Meta:
        model=student
        fields='__all__'