"""
preguntar al usuario un animal (perro, gato, pez)
si el animal es perro imprimir "Guau"
si el animal es gato imprimir "Miau"
si el animal es pez imprimir "Blub"
y si el animal no es ninguno de esos imprimir "Animal no reconocido"
"""

animal = input("Ingrese un animal: ")

match animal:
    case "perro":
        print("Guau")
    case "gato":
        print("Miau")
    case "pez":
        print("Blub")
    case _:
        print("El animal no es valido.")