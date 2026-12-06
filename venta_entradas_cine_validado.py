precio_entrada = 5000
while True:
    print ("* * * Nuevo cliente * * *")
    try:
        cantidad = int (input("Cuantas entradas quiere comprar?"))
        if cantidad <= 0:
            print ("La cantidad debe ser mayor a 0")
            continue
    except ValueError:
        print("El valor debe ser un numero entero")
        continue
    
    total = cantidad * precio_entrada
    print (f"El total a pagar por {cantidad} entradas: ${total}")

    continuar = input ("Desea continuar: s/n?")
    if continuar.lower() != 's':
        print("Adiós!")
        break