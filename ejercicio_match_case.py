"""
Ejercicio 3:
Escribir un programa que solicite al usuario un numero del 1 al 7
si es 1 es imprimir "Lunes"
"""

num = int(input("Ingrese un numero del 1 al 7: "))

"""
if num == 1:
    print("Lunes")
elif num == 2:
    print("Martes")
elif num == 3:
    print("Miercoles")
elif num == 4:
    print("Jueves")
elif num == 5:
    print("Viernes")
elif num == 6:
    print("Sabado")
elif num == 7:
    print("Domingo")
"""
    
match num:
    case 1:
        print("Lunes")
    case 2:
        print("Martes")
    case 3:
        print("Miercoles")
    case 4:
        print("Jueves")
    case 5:
        print("Viernes")
    case 6:
        print("Sabado")
    case 7:
        print("Domingo")
    case _:
        print("Número no valido")