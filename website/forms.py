from django import forms
from .models import Proyecto

class ProyectoForm(forms.ModelForm):
    class Meta:
        model = Proyecto
        fields = ['titulo', 'resumen', 'descripcion', 'imagen', 'keywords']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 5}),
        }
