estudiantes = ["brenda", "Bruno", "Lucia", "Diego", "Elena", "Facundo", "Gabriela", "Lautaro"]

print("Lista de estudiantes actual:")
print(estudiantes)

# Preguntamos al usuario qué desea hacer
accion = input("¿Desea agregar un estudiante o eliminar uno existente? (agregar/eliminar): ").strip().lower()

if accion == "agregar":
    # Si quiere agregar, pedimos el nombre del nuevo estudiante
    nuevo_estudiante = input("Ingrese el nombre del nuevo estudiante: ").strip()
# Lo agregamos a la lista
    estudiantes.append(nuevo_estudiante)  
    print(f"{nuevo_estudiante} fue agregado a la lista.")

elif accion == "eliminar":
    # Si quiere eliminar, pedimos el nombre del estudiante a eliminar
    estudiante_a_eliminar = input("Ingrese el nombre del estudiante a eliminar: ").strip()
    if estudiante_a_eliminar in estudiantes:
# Lo eliminamos de la lista
        estudiantes.remove(estudiante_a_eliminar)  
        print(f"{estudiante_a_eliminar} fue eliminado de la lista.")
    else:
        print(f"{estudiante_a_eliminar} no se encuentra en la lista.")

else:
    print("Acción no reconocida. No se realizaron cambios.")

print("Lista final de estudiantes:")
print(estudiantes)