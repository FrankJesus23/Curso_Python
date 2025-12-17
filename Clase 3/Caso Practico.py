print("-------Bienvenido Usuario---------")
nombre=input("Por favor Ingresa tu Nombre: ")
año=int (input("Por favor Ingresa el año en el que naciste: "))
edad=2025-año
mi_lista=[nombre]
mi_lista.append(edad)
Lista_Videojuegos=[]
Primer_Videojuego=input("Ingresa 1  videojuego favorito: ")
Lista_Videojuegos.append(Primer_Videojuego)
Segundo_Videojuego=input("Ingresa 2  videojuego favorito: ")
Lista_Videojuegos.append(Segundo_Videojuego)
tercer_Videojuego=input("Ingresa 3  videojuego favorito: ")
Lista_Videojuegos.append(tercer_Videojuego)
print(f"Tu lista de Video juegos es la siguiente:{Lista_Videojuegos} ")
Juego_Favorito=Lista_Videojuegos.pop(0)
mi_lista.extend(Lista_Videojuegos)
mi_lista.insert(0,True)
Mayor_edad= "Es mayor de edad"if edad>=18 else "No es mayor de edad"
Nombre_Largo="Nombre largo" if len(nombre) > 10 else "Nombre corto"
Game= "Gamer" if "pacman" in Lista_Videojuegos else "El juego pacman no esta en la lista"
print("-----------------------------------------------")
print("\tResulatdos Finales de la encuesta:\n ")
print(mi_lista)
print(Mayor_edad)
print("El juego favorito es:",Juego_Favorito)
print(Game)
print(Nombre_Largo)