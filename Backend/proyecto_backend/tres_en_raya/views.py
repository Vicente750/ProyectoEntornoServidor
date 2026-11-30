"""Views for the tres_en_raya application (Unit 5 - Task 2 with Sessions)."""

from django.shortcuts import render


def tres_en_raya(request):
    """
    Game logic for Tic-Tac-Toe stored securely in request.session.
    [Unit 5 - Task 2] Board and turn are stored server-side to prevent tampering.
    """
    # [UT 5 - Tarea 1] Contador de páginas visitadas en la sesión
    request.session['visitas'] = request.session.get('visitas', 0) + 1

    # -------------------------------------------------------------------------
    # 1. CASO INICIAL / REINICIO: Si no hay tablero en sesión o se pide reiniciar
    # -------------------------------------------------------------------------
    reiniciar = request.GET.get('reiniciar') == '1'
    if 'tablero' not in request.session or reiniciar:
        request.session['tablero'] = ['-'] * 9
        request.session['turno'] = 'X'
        request.session['mensaje'] = 'Turn of X'
        request.session['terminado'] = False
        request.session.modified = True

    # -------------------------------------------------------------------------
    # 2. CASO POST: El usuario hace clic en una casilla
    # -------------------------------------------------------------------------
    elif request.method == 'POST':
        # Leemos el tablero y el turno directamente de la sesión (servidor)
        tablero = request.session.get('tablero', ['-'] * 9)
        turno = request.session.get('turno', 'X')
        terminado = request.session.get('terminado', False)

        try:
            posicion = int(request.POST.get("posicion", 0))
        except (ValueError, TypeError):
            posicion = 0

        # Si la casilla está libre y el juego no ha terminado, colocamos la ficha
        if 0 <= posicion < 9 and tablero[posicion] == '-' and not terminado:
            tablero[posicion] = turno

            # Comprobamos las 8 combinaciones ganadoras
            lineas_ganadoras = [
                (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Filas horizontales
                (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columnas verticales
                (0, 4, 8), (2, 4, 6)              # Diagonales
            ]

            hay_ganador = False
            for a, b, c in lineas_ganadoras:
                if tablero[a] == tablero[b] == tablero[c] and tablero[a] != '-':
                    hay_ganador = True
                    break

            if hay_ganador:
                request.session['mensaje'] = f"Player {turno} won the game!"
                request.session['terminado'] = True
            elif '-' not in tablero:
                request.session['mensaje'] = "It's a draw! No remaining cells."
                request.session['terminado'] = True
            else:
                # Alternamos el turno: 'X' -> 'O' o 'O' -> 'X'
                turno = 'O' if turno == 'X' else 'X'
                request.session['turno'] = turno
                request.session['mensaje'] = f"Turn of {turno}"

            # Guardamos el tablero y marcamos la sesión como modificada
            request.session['tablero'] = tablero
            request.session.modified = True

    # -------------------------------------------------------------------------
    # 3. Contexto para la plantilla HTML (obtenido directamente de la sesión)
    # -------------------------------------------------------------------------
    contexto = {
        'tablero': request.session.get('tablero', ['-'] * 9),
        'turno': request.session.get('turno', 'X'),
        'mensaje': request.session.get('mensaje', 'Turn of X'),
        'terminado': request.session.get('terminado', False),
    }
    return render(request, 'tres_en_raya/tres_en_raya.html', contexto)
