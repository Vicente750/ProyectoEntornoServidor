"""URL configuration for the calendario application."""

from django.urls import path
from . import views

# [Unit 3 - Task 2] Namespace for the calendario application
app_name = 'calendario'

urlpatterns = [
    # Parameterized route matching dates (e.g. /calendario/26-10-2026)
    path('<str:fecha>', views.calendario, name='calendario'),
]
