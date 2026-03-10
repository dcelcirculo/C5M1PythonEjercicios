"""
i = 1

while i <= 10:
    print(i*7)
    i += 1
print("Ya terminó el ciclo")
"""

tabla = int(input("Ingrese el numero de la tabla que desea imprimir: "))
i = 1

while i <= 10:
    print(f"{i} * {tabla} = {i*tabla}")
    i += 1
print("Terminado")