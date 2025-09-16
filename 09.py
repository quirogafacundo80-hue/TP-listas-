# Inicializar tablero 3x3
tablero = [["-" for _ in range(3)] for _ in range(3)]

turno = "X"
jugadas = 0  # Contador de fichas colocadas

while jugadas < 9:
    # Mostrar tablero
    for fila in tablero:
        print(" ".join(fila))
    print()  # línea en blanco

    # Pedir fila y columna válidas
    while True:
        fila_input = input(f"Jugador {turno}, ingresa la fila (0,1,2): ")
        col_input = input(f"Jugador {turno}, ingresa la columna (0,1,2): ")
        
        if fila_input.isdigit() and col_input.isdigit():  # Validar números
            fila = int(fila_input)
            columna = int(col_input)
            
            if 0 <= fila <= 2 and 0 <= columna <= 2:
                if tablero[fila][columna] == "-":  # Casilla libre
                    tablero[fila][columna] = turno
                    jugadas += 1  # Incrementa solo si la jugada es válida
                    break  # Salir del bucle de input
                else:
                    print("La casilla ya está ocupada, elige otra.")
            else:
                print("Fila y columna deben estar entre 0 y 2.")
        else:
            print("Ingresa números válidos.")
    
    # Cambiar turno
    turno = "O" if turno == "X" else "X"

# Mostrar tablero final
for fila in tablero:
    print(" ".join(fila))
print("Juego terminado")