"""URL configuration for the catalog application."""

from django.urls import path
from . import views

# [Unit 3 - Task 2] Namespace definition for normalizing URLs in catalog app
app_name = 'catalog'

urlpatterns = [
    # Named route accessible as 'catalog:catalog_index'
    path('', views.catalog_view, name='catalog_index'),
]
