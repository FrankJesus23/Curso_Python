print("-----Reto del dia 7-------")
print("-----Datos de estudiantes en curso---------")
Base_datos_Estudiantes={}
materias_validadas=()
calificaiones=[]
continuar = True
while continuar:
    print("---Lista de Opciones:")
    print("\n1.-REGISTRAR\n2.-BUSCAR\n3.-PROMEDIO\n4.-VER_TODOS\n5.-CURSOS_UNICOS\n6.-SALIR")
    Opcion=input("Escribe exactamente una de las opciones: ")
    if Opcion =="REGISTRAR":
        num_alumnos = int(input("Ingresa el num de alumnos a registrar: "))
        for i in range(num_alumnos):
            nombre = input(f"Ingrese el nombre del alumno {i+1}: ")
            Id = input("Ingresa el ID para cada alumno apartir del '100': ")
            calificacion = float(input(f"Ingrese la calificación de {nombre}: "))
            Base_datos_Estudiantes[Id] = {
            "nombre": nombre,
            }
    print("Nombre del user:", Base_datos_Estudiantes["nombre"])






    elif opcion == "SALIR":
        print("-------Saliendo del programa--------")
        continuar = False

    else:
        print("-------Opción no válida------")

    # Opcion volver a ver menú (solo si no salió)
    if continuar:
        respuesta = input("\n¿Deseas volver al menú? (s/n): ").lower()
        if respuesta != "s":
            continuar = False
            print("👋 Programa finalizado.")


#Base_datos_Estudiantes["user 100"]={
