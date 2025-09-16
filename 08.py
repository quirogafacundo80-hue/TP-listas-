estudiantes = ['facu', 'brenda', 'esteban', 'carlos', 'lucía']

# Nombres de materias
materias = ['Matemática', 'Física', 'Química']

notas = [
    [8, 7, 9],   
    [6, 9, 7],   
    [10, 8, 9],  
    [7, 6, 8],   
    [9, 9, 10],]

print("=== Promedio por estudiante ===")
promedios_estudiantes = []
for i, notas_est in enumerate(notas):
    promedio = sum(notas_est) / len(notas_est)
    promedios_estudiantes.append(promedio)
    print(f"{estudiantes[i]}: {promedio:.2f}")

# Promedio por materia
print("\n=== Promedio por materia ===")
promedios_materias = []
for j in range(len(materias)):
    promedio = sum(notas[i][j] for i in range(len(estudiantes))) / len(estudiantes)
    promedios_materias.append(promedio)
    print(f"{materias[j]}: {promedio:.2f}")