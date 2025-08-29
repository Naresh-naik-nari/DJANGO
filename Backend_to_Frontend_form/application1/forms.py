from django import forms
from application1.models import products

class ProductsForm(forms.ModelForm):  # Use PascalCase and correct spelling of ModelForm
    class Meta:
        model = products
        fields ='__all__'
