# lista vacia para guardar productos
productos = []

# Pedir al usuario que ingrese 5 productos
print("Ingrese 5 productos:")
for i in range(5):
    producto = input(f"Ingrese el producto {i + 1}: ")
    # Agregamos el producto a la lista con .append
    productos.append(producto)  


# sorted(lista) devuelve una nueva lista ordenada
productos_ordenados = sorted(productos)

print("\nLista de productos ordenada alfabéticamente:")
print(productos_ordenados)

producto_a_eliminar = input("\nIngrese el nombre del producto que desea eliminar: ")

# Verificamos si el producto existe en la lista
if producto_a_eliminar in productos_ordenados:
#eliminar producto usando .remove
    productos_ordenados.remove(producto_a_eliminar) 
    print("\nProducto eliminado correctamente.")
else:
    print("\nEl producto no se encuentra en la lista.")

print("\nLista actualizada de productos:")
print(productos_ordenados)