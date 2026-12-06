while True:
    try:
        n = int(input("Ingrese cantidad de personas: "))
        if n > 0:
            break
        print("La cantidad debe ser mayor a 0.")
    except ValueError:
        print("Debe ingresar un número entero.")

cont = 0
sumaEdad = 0
contMasculino = 0
contFemenino = 0
mayorEdad = 0

while cont < n:
    cont += 1
    print("Ingrese datos persona N° " + str(cont))
    while True:
        try:
            edad = int(input("Edad: "))
            if edad >= 0:
                break
            print("La edad no puede ser negativa.")
        except ValueError:
            print("Debe ingresar un número entero.")

    while True:
        genero = input("Género [F]=Femenino o [M]=Masculino: ").upper()
        if genero in ("F", "M"):
            break
        print("Género no válido. Ingrese F o M.")

    if genero == "M":
        sumaEdad += edad
        contMasculino += 1
    if genero == "F" and edad > 30:
        contFemenino += 1
    if mayorEdad < edad:
        mayorEdad = edad

if contMasculino != 0:
    prom = sumaEdad / contMasculino
    print("El promedio de las edades de los hombres es " + str(round(prom)))
else:
    print("No se ingresaron hombres")
print("La cantidad de mujeres mayores a 30 años es " + str(contFemenino))
print("La mayor edad es " + str(mayorEdad))
