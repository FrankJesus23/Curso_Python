print("--------Buen dia Profesor------------")
num_alumnos = int(input("Ingrese el número de alumnos a registrar: "))
nombres = []
calificaciones = []

for i in range(num_alumnos):
    nombre = input(f"Ingrese el nombre del alumno {i+1}: ")
    calificacion = float(input(f"Ingrese la calificación de {nombre}: "))
    nombres.append(nombre)
    calificaciones.append(calificacion)

aprobados = []
reprobados = []
excelentes = []

promedio = sum(calificaciones) / num_alumnos

for i in range(num_alumnos):
    calif = calificaciones[i]
    nombre = nombres[i]

    if calif < 5:
        reprobados.append(nombre)
    elif calif >= 6 and calif < 10:
        aprobados.append(nombre)
    elif calif == 10:
        excelentes.append(nombre)

print("\n--- Datos finales del salon ---")
print(f"Total de estudiantes: {num_alumnos}")
print(f"Promedio general del grupo: {promedio:.2f}")
print(f"Calificación más baja: {min(calificaciones)}")
print(f"Calificación más alta: {max(calificaciones)}")

print("\nLista de excelentes (10):", excelentes)
print("Lista de aprobados (6 a 9):", aprobados)
print("Lista de reprobados (<5):", reprobados)
