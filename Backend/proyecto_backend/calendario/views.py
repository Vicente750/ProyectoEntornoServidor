"""Views for the calendario application."""

from datetime import datetime
from django.shortcuts import render


def calendario(request, fecha):
    """
    Handle dynamic date requests passed as URL parameter in 'DD-MM-AAAA' format.

    [Unit 3 - Task 2] Validates date, extracts day, month, and year,
    and returns either fecha.html with context dictionary or error.html if invalid.
    """
    # [UT 5 - Tarea 1] Contador de páginas visitadas en la sesión
    request.session['visitas'] = request.session.get('visitas', 0) + 1

    month_names = {
        1: 'Enero', 2: 'Febrero', 3: 'Marzo', 4: 'Abril',
        5: 'Mayo', 6: 'Junio', 7: 'Julio', 8: 'Agosto',
        9: 'Septiembre', 10: 'Octubre', 11: 'Noviembre', 12: 'Diciembre'
    }

    try:
        # Validate format DD-MM-YYYY strictly using Python datetime
        parsed_date = datetime.strptime(fecha, "%d-%m-%Y")
        mi_dia = parsed_date.day
        mi_mes_num = parsed_date.month
        mi_mes = f"{month_names.get(mi_mes_num, '')} ({mi_mes_num})"
        mi_ano = parsed_date.year
        mensaje = "Fecha procesada y validada correctamente"

        # Context dictionary passed to the template
        context = {
            'dia': mi_dia,
            'mes': mi_mes,
            'ano': mi_ano,
            'mensaje': mensaje,
            'fecha_original': fecha,
        }
        return render(request, 'calendario/fecha.html', context)

    except ValueError:
        # If the user enters an invalid date format or an impossible calendar date
        error_context = {
            'fecha_erronea': fecha,
            'mensaje_error': 'El formato de fecha no es válido. Debe introducirse exactamente como DD-MM-AAAA (ejemplo: 26-10-2026).',
        }
        return render(request, 'calendario/error.html', error_context)
