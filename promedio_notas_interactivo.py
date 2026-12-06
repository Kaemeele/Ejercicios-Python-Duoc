# Ejercicio 2: Realizar un programa que permita obtener el promedio de las notas de la segunda
# evaluación de nuestro curso, el ingreso es hasta que el usuario lo desee

cont = 0
sumaNotas = 0
resp = "S"
while resp == "S":
    cont += 1
    while True:
        try:
            nota = float(input("Ingrese nota alumno N° " + str(cont) + ": "))
            break
        except ValueError:
            print("Debe ingresar una nota válida.")
    sumaNotas += nota

    while True:
        resp = input("Desea ingresar otra nota S/N: ").upper()
        if resp in ("S", "N"):
            break
        print("Respuesta no válida. Ingrese S o N.")

prom = sumaNotas / cont
print("El promedio de la segunda prueba es " + str(round(prom, 1)))
