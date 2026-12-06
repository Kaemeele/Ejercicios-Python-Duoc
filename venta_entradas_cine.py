# Procesar múltiples clientes en un cine.

precio_entrada = 5000
while True: #Ciclo que se ejecuta por cada cliente
    print ("\n --- Cliente nuevo ---")
    cantidad_entradas = 0   #Contador de 1 en 1
    total_cliente = 0       #Acumulador o sumador variable

    while True: #Ciclo que se ejecuta por cada entrada que quiere el cliente
        entrada = input ("Desea comprar una entrada s/n?")
        if entrada.lower() == 's':
            cantidad_entradas += 1
            total_cliente += precio_entrada
        elif entrada.lower() == 'n':
            break
        else:
            print("Respuesta no válida es s o n")
    
    print(f"Total a pagar por {cantidad_entradas} entradas: ${total_cliente}")

    while True:
        continuar = input("Desea procesar otro cliente: S/N? ").lower()
        if continuar in ("s", "n"):
            break
        print("Respuesta no válida, ingrese s o n")

    if continuar == "n":
        print("Fin de las ventas, caja cerrada")
        break

