while True:
    try:
        n = int(input("\n\tCuántos números pares desea ver: "))
        if n > 0:
            break
        print("Debe ingresar una cantidad mayor a 0.")
    except ValueError:
        print("Debe ingresar un número entero.")

cont = 0
gen = 2
print("\nLos " + str(n) + " primeros pares positivos son: ")
while cont < n:
    cont += 1
    if cont == n:
        print(gen)
    else:
        print(gen, end=", ")
    gen += 2
