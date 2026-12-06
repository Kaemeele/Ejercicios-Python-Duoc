# Variables fijas
precio_manzana = 1450
precio_platano = 2550
precio_durazno = 3100
precio_cereza = 2900

# Acumuladores
total_recaudado = 0
clientes_sobre_20000 = 0
kilos_manzanas = 0
numero_cliente = 0

# Menú principal
while True:
    print("\n******** Todo Fresquito ********")
    print("===============================")
    print("[1] -> Lista de precios")
    print("[2] -> Comprar")
    print("[3] -> Reportes")
    print("[4] -> Salir")
    opcion = input("Elija opción: ")

    if opcion == "1":
        print("\n\tLista de Precios")
        print(f"Manzana => ${precio_manzana}")
        print(f"Plátano => ${precio_platano}")
        print(f"Durazno => ${precio_durazno}")
        print(f"Cereza => ${precio_cereza}")

    elif opcion == "2":
        numero_cliente += 1
        total_cliente = 0
        print(f"\n****** Cliente N° {numero_cliente} ******")

        while True:
            print("\nSeleccione fruta:")
            print("[1] -> Manzana")
            print("[2] -> Plátano")
            print("[3] -> Durazno")
            print("[4] -> Cereza")
            fruta_op = input("Elija opción: ")

            if fruta_op == "1":
                nombre = "Manzana"
                precio = precio_manzana
            elif fruta_op == "2":
                nombre = "Plátano"
                precio = precio_platano
            elif fruta_op == "3":
                nombre = "Durazno"
                precio = precio_durazno
            elif fruta_op == "4":
                nombre = "Cereza"
                precio = precio_cereza
            else:
                print("Opción no válida.")
                continue

            while True:
                try:
                    kilos = float(input(f"¿Cuántos kilos de {nombre} desea?: "))
                    if kilos > 0:
                        break
                    print("Cantidad no válida. Debe ser mayor a 0.")
                except ValueError:
                    print("Debe ingresar un número.")

            subtotal = kilos * precio
            total_cliente += subtotal

            if fruta_op == "1":
                kilos_manzanas += kilos

            while True:
                otra = input("¿Desea llevar otra fruta? (s/n): ").lower()
                if otra in ("s", "n"):
                    break
                print("Respuesta no válida. Ingrese 's' o 'n'.")
            if otra == "n":
                break

        print(f"\nTotal a pagar: ${int(total_cliente)}")
        total_recaudado += total_cliente
        if total_cliente > 20000:
            clientes_sobre_20000 += 1

    elif opcion == "3":
        print("\n***** Reportes Todo Fresquito *****")
        print("=======================================")
        print(f"Total recaudado en las ventas: ${int(total_recaudado)}")
        print(f"Clientes que pagaron más de $20.000: {clientes_sobre_20000}")
        print(f"Kilos vendidos en Manzanas: {kilos_manzanas}")
        print("=======================================")

    elif opcion == "4":
        print("Gracias por usar Todo Fresquito. ¡Hasta pronto!")
        break

    else:
        print("Opción inválida. Intente nuevamente.")