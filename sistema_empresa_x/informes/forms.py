from django import forms
from .models import InformeComercial

class InformeForm(forms.ModelForm):
    class Meta:
        model = InformeComercial
        fields = ['titulo', 'central', 'analisis_gestion', 'grafico_evidencia'] # <--- Agregamos el gráfico
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título del informe'}),
            'central': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Zona/Central'}),
        }