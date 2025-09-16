# crear la lista []
notas = [5, 8, 10, 2, 5, 5,4, 7, 6, 9]

# Mostrar la lista completa
print("Lista completa de notas:", notas)

# Calcular el promedio de las notas
# sum() suma todos los elementos de la lista
# len() cuenta cuántos elementos hay en la lista
promedio = sum(notas) / len(notas)
print("Promedio de notas:", promedio)

# Indicar la nota más alta y la más baja

# max() devuelve el valor máximo
nota_mas_alta = max(notas)  
# min() devuelve el valor mínimo
nota_mas_baja = min(notas)  

print("La nota más alta es:", nota_mas_alta)
print("La nota más baja es:", nota_mas_baja)