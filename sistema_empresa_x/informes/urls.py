from django.urls import path
from .views import (
    InformeListView, 
    InformeDetalle, 
    InformeCreateView, 
    InformeUpdateView, 
    InformeDelete, 
    about
)

urlpatterns = [
    # Reemplazamos 'lista_informes' por la Clase
    path('', InformeListView.as_view(), name='lista_informes'),
    
    path('about/', about, name='about'),
    
    # Reemplazamos 'crear_informe' por la Clase
    path('nuevo/', InformeCreateView.as_view(), name='crear_informe'),
    
    # Reemplazamos 'editar_informe' por la Clase (y usamos pk en vez de id)
    path('editar/<int:pk>/', InformeUpdateView.as_view(), name='editar_informe'),
    
    path('detalle/<int:pk>/', InformeDetalle.as_view(), name='detalle_informe'),
    path('eliminar/<int:pk>/', InformeDelete.as_view(), name='eliminar_informe'),
]