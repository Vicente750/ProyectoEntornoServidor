"""URL configuration for the tres_en_raya application."""

from django.urls import path
from . import views

# [Unit 4 - Task 1] Namespace for tres_en_raya app
app_name = 'tres_en_raya'

urlpatterns = [
    path('', views.tres_en_raya, name='tres_en_raya'),
]
