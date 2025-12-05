from django import forms
from app.models import *
class CountryMF(forms.ModelForm):
    class Meta:
        model=Country
        fields='__all__'
class CapitalMF(forms.ModelForm):
    class Meta:
        model=Capital
        fields='__all__'