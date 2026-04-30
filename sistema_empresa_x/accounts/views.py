from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import PasswordChangeView

from .forms import RegistroForm, UserEditForm, PerfilForm
from .models import Perfil

# 1. Registro de Usuario (CBV)
class SignUpView(CreateView):
    # Usamos tu RegistroForm que seguramente ya tiene username, email y password
    form_class = RegistroForm 
    template_name = 'accounts/signup.html'
    success_url = reverse_lazy('login')

# 2. Edición de Perfil (FBV - Es mejor para manejar dos formularios juntos)
@login_required
def editar_perfil(request):
    perfil, created = Perfil.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        u_form = UserEditForm(request.POST, instance=request.user)
        p_form = PerfilForm(request.POST, request.FILES, instance=perfil)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            return redirect('lista_informes')
    else:
        u_form = UserEditForm(instance=request.user)
        p_form = PerfilForm(instance=perfil)
    
    return render(request, 'accounts/editar_perfil.html', {
        'u_form': u_form,
        'p_form': p_form
    })

# 3. Cambio de Contraseña (CBV + Mixin)
class CambioPasswordView(LoginRequiredMixin, PasswordChangeView):
    template_name = 'accounts/cambio_password.html'
    success_url = reverse_lazy('lista_informes')