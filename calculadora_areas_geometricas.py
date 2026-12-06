import math

def leer_positivo(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
            print("El valor debe ser mayor a 0.")
        except ValueError:
            print("Debe ingresar un número válido.")

op = 1
while op != 4:
    print("""\n\t  Figuras
1.- Triángulo
2.- Cuadrado
3.- Círculo
4.- Salir""")
    try:
        op = int(input("    Elija opción: "))
    except ValueError:
        print("Debe ingresar un número entero.")
        continue

    if op == 1:
        base = leer_positivo("Ingrese la base del triángulo: ")
        altura = leer_positivo("Ingrese la altura: ")
        area = base * altura / 2
        print("El área del triángulo es " + str(round(area, 1)))
    elif op == 2:
        lado = leer_positivo("Ingrese la medida del lado del cuadrado: ")
        area = lado ** 2
        print("El área del cuadrado es " + str(round(area, 1)))
    elif op == 3:
        radio = leer_positivo("Ingrese la medida del radio del círculo: ")
        area = math.pi * radio ** 2
        print("El área del círculo es " + str(round(area, 1)))
    elif op == 4:
        print("Saliendo...")
    else:
        print("Opción inválida. Elija entre 1 y 4.")
