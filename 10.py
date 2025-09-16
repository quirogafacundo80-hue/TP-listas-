productos = ['Producto A', 'Producto B', 'Producto C', 'Producto D']
dias = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
#una lista por cada producto que contiene las ventas de los 7 dias
ventas = [ [10, 12, 11, 14, 13, 15, 16],
    [8, 9, 7, 10, 12, 8, 9],
    [5, 6, 7, 5, 6, 7, 8],
    [9, 11, 10, 12, 14, 13, 12]]


print("-----total de ventas por producto -----")
total_productos = []
# len() muestra la cantidad de elementos en la lista que serian 4

for i in range(len(ventas)):
    total = 0
    for venta in ventas[i]:
        total += venta 
# .append() agrega un valor al final de la lista
    total_productos.append(total)
    print(f"{productos[i]}: {total} unidades")

# Total por día sin usar sum()
ventas_por_dia = []
for j in range(len(dias)):
    total_dia = 0
    for i in range(len(productos)):
        total_dia += ventas[i][j]
    ventas_por_dia.append(total_dia)

# Día con mayores ventas
max_ventas = ventas_por_dia[0]
indice_max = 0
for k in range(1, len(ventas_por_dia)):
    if ventas_por_dia[k] > max_ventas:
        max_ventas = ventas_por_dia[k]
        indice_max = k
print(f"\nDía con mayores ventas: {dias[indice_max]} ({max_ventas} unidades)")

# Producto más vendido
max_producto = total_productos[0]
indice_producto = 0
for k in range(1, len(total_productos)):
    if total_productos[k] > max_producto:
        max_producto = total_productos[k]
        indice_producto = k
print(f"\nProducto más vendido en la semana: {productos[indice_producto]} ({max_producto} unidades)")