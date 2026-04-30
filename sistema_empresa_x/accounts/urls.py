from django.urls import path
from .views import SignUpView, editar_perfil
from django.contrib.auth.views import LogoutView, LoginView

urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
    path('login/', LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', LogoutView.as_view(template_name='registration/logout.html'), name='logout'),
    path('perfil/', editar_perfil, name='editar_perfil'),
]