from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
# Importamos la vista de inicio (asegurate de que exista en informes/views.py)
from informes.views import inicio 

urlpatterns = [
    # 1.  La página de bienvenida
    path('', inicio, name='inicio'), 

    path('admin/', admin.site.urls),
    path('pages/', include('informes.urls')),
    
    # 2. Rutas de autenticación y cuentas
    path('accounts/', include('django.contrib.auth.urls')), # Login/Logout estándar
    path('accounts/', include('accounts.urls')), # Tus vistas personalizadas (Perfil/Avatar)
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

   
def inicio(request):
    return render(request, 'informes/lista_informes.html')