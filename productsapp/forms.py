from django import forms
from .models import Products


class ProductsForm(forms.ModelForm):
    class Meta:
        models = Products
        fields = '__all__'
