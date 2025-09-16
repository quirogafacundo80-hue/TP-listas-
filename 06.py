num = [5,4,7,8,9,10,3]

print("Lista :", num)

ultimo = num[-1]

# Rotamos la lista hacia la derecha
# Desplazamos todos los elementos una posición a la derecha
for i in range(len(num)-1, 0, -1):
    num[i] = num[i-1]

# Ponemos el último elemento al principio
num[0] = ultimo

# Mostramos la lista rotada
print("Lista rotada hacia la derecha:", num)