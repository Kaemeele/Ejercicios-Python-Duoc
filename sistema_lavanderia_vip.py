contCliente = 1
totalRecaudado = 0
cantidadKing = 0
contClienteMas3 = 0
mayor = 0
numCliente = 0
cantidadVip = 0

while True:
    print("""\n******** Quedan como nuevas **********
==============================
[1]-> Juegos Sábanas (1 plaza)
[2]-> Juegos Sábanas (1.5 plazas)
[3]-> Juegos Sábanas (2 plazas)
[4]-> Juegos Sábanas (King)
[5]-> Reportes
[6]-> Salir del Sistema""")

    try:
        op = int(input("   Elija Opción: "))
    except ValueError:
        print("\n\tDebe ingresar un número entero entre 1 y 6.")
        continue

    if 1 <= op <= 4:
        print("\n\tAtendiendo Cliente N° " + str(contCliente))
        totalPago = 0
        sumaSabanas = 0

        while True:
            while True:
                try:
                    cant = int(input("Cantidad de juegos de sábanas: "))
                    if cant > 0:
                        break
                    print("\n\tLa cantidad debe ser mayor a 0.")
                except ValueError:
                    print("\n\tDebe ingresar un número entero.")

            sumaSabanas += cant
            if op == 1:
                valor = 1500
            elif op == 2:
                valor = 2000
            elif op == 3:
                valor = 2500
            else:
                cantidadKing += cant
                valor = 3000

            totalPago += cant * valor

            while True:
                resp = input("Desea lavar otro tipo S/N: ").upper()
                if resp in ("S", "N"):
                    break
                print("\n\tSólo debe ser S o N.")

            if resp == "N":
                break

            print("""\nSeleccione otro tipo de sábana:
[1]-> Juegos Sábanas (1 plaza)
[2]-> Juegos Sábanas (1.5 plazas)
[3]-> Juegos Sábanas (2 plazas)
[4]-> Juegos Sábanas (King)""")
            while True:
                try:
                    op = int(input("   Elija Opción: "))
                    if 1 <= op <= 4:
                        break
                    print("\n\tLa opción debe ser entre 1 y 4.")
                except ValueError:
                    print("\n\tDebe ingresar un número entero.")

        while True:
            vip = input("Es vip S/N: ").upper()
            if vip in ("S", "N"):
                break
            print("\n\tSólo debe ser S o N.")

        if vip == "S":
            cantidadVip += 1
            desc = totalPago * 0.2
        else:
            desc = 0

        totalAPagar = totalPago - desc
        print("\n\tDebe cancelar en caja $" + str(int(totalAPagar)))

        if mayor < totalAPagar:
            mayor = totalAPagar
            numCliente = contCliente

        totalRecaudado += totalAPagar
        if sumaSabanas > 3:
            contClienteMas3 += 1
        contCliente += 1

    elif op == 5:
        print("\n\tReportes")
        print("Total Recaudado $" + str(int(totalRecaudado)))
        print("Cantidad juego sábanas king lavadas: " + str(cantidadKing))
        if mayor == 0:
            print("Aún no se atiende")
        else:
            print("El cliente N° " + str(numCliente) + " es el que canceló más")
        print("Cantidad de clientes que lavaron más de 3 juegos de sábanas: " + str(contClienteMas3))
        print("Cantidad de clientes vip: " + str(cantidadVip))

    elif op == 6:
        print("\n\tSaliendo del sistema...")
        break

    else:
        print("\n\tOpción inválida. Elija una opción del 1 al 6.")
