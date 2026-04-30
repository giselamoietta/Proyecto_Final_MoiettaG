from django.contrib import admin
from .models import Perfil


@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    # Agregamos __str__ para que aparezca en la tabla
    list_display = ('user', 'avatar', '__str__')