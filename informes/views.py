from django.shortcuts import render
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import InformeComercial

# --- Vistas de Información General ---

def about(request):
    return render(request, 'informes/about.html')

# 1. Vista de Lista (Página Principal de Informes)
class InformeListView(ListView):
    model = InformeComercial
    template_name = 'informes/lista_informes.html'
    context_object_name = 'informes'

# 2. Vista de Detalle
class InformeDetalle(DetailView):
    model = InformeComercial
    template_name = 'informes/detalle_informe.html'
    
# 3. Vista de Creación
class InformeCreateView(LoginRequiredMixin, CreateView):
    model = InformeComercial
    template_name = 'informes/crear_informe.html'
    # IMPORTANTE: Los nombres deben coincidir EXACTO con tu models.py
    fields = ['titulo', 'central', 'analisis_gestion', 'grafico_evidencia']
    success_url = reverse_lazy('lista_informes')

    # Este método asigna el autor automáticamente 
    def form_valid(self, form):
        form.instance.user = self.request.user # Si el campo en el modelo es 'user'
        # O si el campo se llama 'autor' como vimos antes:
        form.instance.autor = self.request.user
        return super().form_valid(form)

# 4. Vista de Edición 
class InformeUpdateView(LoginRequiredMixin, UpdateView):
    model = InformeComercial
    template_name = 'informes/crear_informe.html'
    fields = ['titulo', 'central', 'analisis_gestion', 'grafico_evidencia']
    success_url = reverse_lazy('lista_informes')

# 5. Vista de Eliminación
class InformeDelete(LoginRequiredMixin, DeleteView):
    model = InformeComercial
    template_name = 'informes/eliminar_informe.html' # El nombre que pide tu terminal
    success_url = reverse_lazy('lista_informes')

def inicio(request):
    return render(request, 'informes/lista_informes.html')