"""Project-level views handling core landing pages."""

from django.shortcuts import render


def homepage(request):
    """
    Render the homepage of the project.
    [Punto 1 y 5] Returns the home.html template.
    """
    return render(request, 'home.html')


def contact(request):
    """
    Render the contact page containing a simple HTML form.
    [Unit 3 - Task 1] Returns the contact.html template.
    """
    return render(request, 'contact.html')