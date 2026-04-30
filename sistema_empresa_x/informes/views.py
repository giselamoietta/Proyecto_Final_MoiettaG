from django.shortcuts import render
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import InformeComercial

from django.contrib.auth.decorators import login_required

@login_required 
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

# 3. Vista de Creación (Protegida)
class InformeCreateView(LoginRequiredMixin, CreateView):
    model = InformeComercial
    template_name = 'informes/crear_informe.html'
    fields = ['titulo', 'descripcion', 'imagen']
    success_url = reverse_lazy('lista_informes')

# 4. Vista de Edición (Protegida)
class InformeUpdateView(LoginRequiredMixin, UpdateView):
    model = InformeComercial
    template_name = 'informes/crear_informe.html'
    fields = ['titulo', 'descripcion', 'imagen']
    success_url = reverse_lazy('lista_informes')

# 5. Vista de Eliminación (Protegida)
class InformeDelete(LoginRequiredMixin, DeleteView):
    model = InformeComercial
    template_name = 'informes/eliminar_informe.html'
    success_url = reverse_lazy('lista_informes')

# 6. Vista Simple (Función)
def about(request):
    return render(request, 'informes/about.html')

