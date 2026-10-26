"""
URL configuration for proyecto_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # [Punto 2 y 5] Página principal (Homepage)
    path('', views.homepage, name='homepage'), #This is to point to the views file so that the page's index can be viewed.
    # [Unit 3 - Task 1] Página de contacto con formulario
    path('contact/', views.contact, name='contact'),
    # [Punto 14 - Etapa 2] Esta línea añade automáticamente todas las urls vinculadas en la app catalog
    path('catalog/', include('catalog.urls')),
    # [Unit 3 - Task 2] Sub-rutas de la aplicación calendario con parámetro de fecha
    path('calendario/', include('calendario.urls')),
]
