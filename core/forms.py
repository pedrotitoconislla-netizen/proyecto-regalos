from django import forms
from .models import RegistroNino

class RegistroForm(forms.ModelForm):
    class Meta:
        model = RegistroNino
        fields = ['nombre_nino', 'edad', 'genero', 'nombre_apoderado']
        widgets = {
            'nombre_nino': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre completo'}),
            'edad': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 8'}),
            'genero': forms.Select(attrs={'class': 'form-select'}),
            'nombre_apoderado': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Padre, madre o tutor'}),
        }