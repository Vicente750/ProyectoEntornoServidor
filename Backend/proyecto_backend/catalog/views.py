"""Views for the catalog application."""

from django.shortcuts import render


def catalog_view(request):
    """
    Render the catalog page showing available products.

    [Punto 13] View returning the catalog template.
    """
    # [UT 5 - Tarea 1] Contador de páginas visitadas en la sesión
    request.session['visitas'] = request.session.get('visitas', 0) + 1
    return render(request, 'catalog/catalog.html')
