from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField # IMPORTANTE: Debes tener instalado django-ckeditor

class InformeComercial(models.Model):
    titulo = models.CharField(max_length=200, verbose_name="Título del Informe")
    central = models.CharField(max_length=100, verbose_name="Central o Zona")
    fecha_informe = models.DateTimeField(auto_now_add=True)
    
    
    analisis_gestion = RichTextField(verbose_name="Análisis de Desvíos y Ventas")
    
    grafico_evidencia = models.ImageField(upload_to='reportes/', null=True, blank=True)
    autor = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.titulo} - {self.central}"