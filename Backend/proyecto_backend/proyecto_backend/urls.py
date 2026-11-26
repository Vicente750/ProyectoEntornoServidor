"""URL configuration for proyecto_backend project."""

from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # [Punto 2 y 5] Página principal (Homepage)
    path('', views.homepage, name='homepage'),
    # [Unit 3 - Task 1] Página de contacto con formulario
    path('contact/', views.contact, name='contact'),
    # [Punto 14 - Etapa 2] Esta línea añade automáticamente todas las urls vinculadas en la app catalog
    path('catalog/', include('catalog.urls')),
    # [Unit 3 - Task 2] Sub-rutas de la aplicación calendario con parámetro de fecha
    path('calendario/', include('calendario.urls')),
    # [Unit 4 - Task 1] Sub-rutas del Tres en Raya
    path('tres-en-raya/', include('tres_en_raya.urls')),
]
