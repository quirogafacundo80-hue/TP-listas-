import random 

# Generar una lista con 15 números enteros al azar entre 1 y 100
numeros = [random.randint(1, 100) for _ in range(15)]  

print("Lista de números generados:", numeros)

# Crear listas separadas para pares e impares
pares = []    
impares = [] 


for num in numeros:
    if num % 2 == 0:  
        pares.append(num)
    else: 
        impares.append(num)


print("Lista de números pares:", pares)
print("Cantidad de números pares:", len(pares))

print("Lista de números impares:", impares)
print("Cantidad de números impares:", len(impares))