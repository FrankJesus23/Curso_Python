print("-------Inventario Espacial-------")
inventario=["Computadoras","Fuente de energía","Tanques de oxigeno","Proviciones"]
print("Tu inventario contiene: ",inventario)
continuar=True

while continuar:
    print("\nLista de Opciones:\n1. AÑADIR\n2. QUITAR\n3. VER\n4. Inspeccionar\n5. SALIR\n")
    opcion=input("Digita el numero de una de las opciones: ")

    # Opcion añadir
    if opcion == "1":
        pieza = input("Escribe el artículo que deseas añadir: ")
        inventario.append(pieza)
        print(f"El artículo: {pieza} ha sido añadido al inventario.")
        print("Inventario Actualizado: ",inventario)

    # Opcion eliminar 
    elif opcion == "2":
        pieza_quitar = input("Escribe el nombre exacto del artículo que deseas quitar: ")
        if pieza_quitar in inventario:
            inventario.remove(pieza_quitar)
            print(f"{pieza_quitar} fue eliminado del inventario.")
        else:
            print(f"{pieza_quitar} no se encuentra en el inventario.")
        print("Inventario Actualizado: ",inventario)


    # Opcion ver 
    elif opcion == "3":
        print("El inventario dentro de la nave es el siguiente:")
        print(inventario)

    elif opcion == "4":
        pieza_inspeccionar=input("Escfribe el nombre exacto del ariticulo a inspeccionar: ")
        if pieza_inspeccionar in inventario:
            posicion = inventario.index(pieza_inspeccionar)
            print(f"-> '{pieza_inspeccionar}' esta en la posición: {posicion}")
            cantidad = inventario.count(pieza_inspeccionar)
            print(f"Tienes '{cantidad}' - '{pieza_inspeccionar}' en el inventario")


    # Opcion salir del programa
    elif opcion == "5":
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
