# Ejercicio 1: Realizar un programa que permita obtener el promedio de las notas de la segunda
# evaluación de los n alumnos de nuestro curso

while True:
    try:
        n = int(input("Ingrese cantidad de alumnos que tiene el curso: "))
        if n > 0:
            break
        print("La cantidad de alumnos debe ser mayor a 0.")
    except ValueError:
        print("Debe ingresar un número entero.")

cont = 0
sumaNotas = 0
while cont < n:
    cont += 1
    while True:
        try:
            nota = float(input("Ingrese nota alumno N° " + str(cont) + ": "))
            break
        except ValueError:
            print("Debe ingresar una nota válida.")
    sumaNotas += nota

prom = sumaNotas / n
print("El promedio de la segunda prueba es " + str(round(prom, 1)))
