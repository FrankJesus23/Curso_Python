print("---------Lista de compras-------------")
lista = ["Huevo", "Papel de baño", "Aceite", "Jabón", "Shampoo"]
print("Tu lista de compras es:", lista)
print("En esta lista puedes (AÑADIR, QUITAR o REVISAR)")

OP = input("Ingresa una de las 3 opciones: ").upper()  # Para no depender de mayúsculas/minúsculas

if OP == "AÑADIR":
    Art_Nuevo = input("Escribe un artículo: ")
    lista.append(Art_Nuevo)
    print("Nueva lista es:", lista)

elif OP == "QUITAR":
    Art_Quitar = int(input("Escribe la posición del artículo a quitar (empezando desde 0): "))
    if 0 <= Art_Quitar < len(lista):
        eliminado = lista.pop(Art_Quitar)
        print(f"\nElemento '{eliminado}' eliminado.")
        print("Nueva lista:", lista)
    else:
        print("\nPosición no válida.")

elif OP == "REVISAR":
    print("La lista actual es:", lista)

else:
    print("Opción inválida.")

print("\nTu lista de compras es:", lista)
print("Este ha sido tu lista de compras del día de hoy")
print("\t--------Fin del programa--------------")
