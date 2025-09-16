datos = [1, 3, 5, 3, 7, 1, 9, 5, 3]
print("Lista original:", datos)


sin_repetir = []

for numero in datos:
    
    if numero not in sin_repetir:
        sin_repetir.append(numero)

# Mostrar resultado
print("Lista sin valores repetidos (manteniendo el orden):", sin_repetir)