"""
Ejercicio 2: elif
de cero a 5 primera infancia
de 6 a 12 infancia
de 13 a 18 adolescencia
mayor de 18 adultez
"""

edad = int(input("Ingrese su edad: "))
if edad < 0:
    print("La edad debe ser mayor que cero")
elif edad >= 0 and edad <=5:
    print("Primera infancia")
elif edad <= 12:
    print("Infancia")
elif edad <= 17:
    print("adolescencia")
else:
    print("Adultez")