"""Views for the tres_en_raya application (Unit 4 - Task 1)."""

from django.shortcuts import render


def tres_en_raya(request):
    """
    Game logic for Tic-Tac-Toe (Tres en Raya) processed entirely on the backend.
    Handles GET for a new game and POST for user moves.
    """
    # [UT 5 - Tarea 1] Contador de páginas visitadas en la sesión
    request.session['visitas'] = request.session.get('visitas', 0) + 1

    # -------------------------------------------------------------------------
    # 1. POST CASE: User clicked on a board cell
    # -------------------------------------------------------------------------
    if request.method == 'POST':
        # Retrieve form data submitted by user
        tablero_str = request.POST.get("tablero", "---------")
        turno = request.POST.get("turno", "X")
        posicion = int(request.POST.get("posicion", 0))

        # Convert board string into a list of 9 characters
        tablero = list(tablero_str)

        # If the clicked cell is free, place current player's mark
        if tablero[posicion] == '-':
            tablero[posicion] = turno

        # Check all 8 winning combinations
        lineas_ganadoras = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Horizontal lines
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Vertical lines
            (0, 4, 8), (2, 4, 6)              # Diagonal lines
        ]

        hay_ganador = False
        for a, b, c in lineas_ganadoras:
            if tablero[a] == tablero[b] == tablero[c] and tablero[a] != '-':
                hay_ganador = True
                break

        # Determine game outcome or switch turn
        if hay_ganador:
            mensaje = f"Player {turno} won the game!"
            terminado = True
        elif '-' not in tablero:
            mensaje = "It's a draw! No remaining cells."
            terminado = True
        else:
            # Alternate turn: 'X' becomes 'O', 'O' becomes 'X'
            turno = 'O' if turno == 'X' else 'X'
            mensaje = f"Turn of {turno}"
            terminado = False

    # -------------------------------------------------------------------------
    # 2. GET CASE: Initial page load or game reset
    # -------------------------------------------------------------------------
    else:
        tablero = ['-'] * 9
        turno = 'X'
        mensaje = 'Turn of X'
        terminado = False

    # -------------------------------------------------------------------------
    # 3. Package context dictionary for template rendering
    # -------------------------------------------------------------------------
    contexto = {
        'tablero': tablero,                 # 9-element list for the {% for %} loop
        'tablero_str': "".join(tablero),    # String representation for <input type="hidden">
        'turno': turno,                     # 'X' or 'O'
        'mensaje': mensaje,
        'terminado': terminado,
    }
    return render(request, 'tres_en_raya/tres_en_raya.html', contexto)
