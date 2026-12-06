while True:
    try:
        n = int(input("\n\tIngrese cantidad total de números: "))
        if n > 0:
            break
        print("La cantidad debe ser mayor a 0.")
    except ValueError:
        print("Debe ingresar un número entero.")

cont = 0
contImpar = 0
sumaPos = 0
sumaPar = 0
contPar = 0

while cont < n:
    cont += 1
    while True:
        try:
            num = int(input("Ingrese número entero: "))
            break
        except ValueError:
            print("Debe ingresar un número entero.")

    if num % 2 != 0:
        contImpar += 1
    if num > 0:
        sumaPos += num
    if num % 2 == 0:
        sumaPar += num
        contPar += 1

print("Cantidad de números impares: " + str(contImpar))
print("Suma de los positivos: " + str(sumaPos))
if contPar != 0:
    prom = sumaPar / contPar
    print("Promedio de los pares: " + str(round(prom)))
else:
    print("No se ingresaron números pares")
