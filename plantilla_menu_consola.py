while True:
    # Parte 1 Menú visual: Opciones
    print("  * * * * MENU PRINCIPAL * * * * ")
    print ("[1].............Opción 1")
    print ("[2].............Opción 2")
    print ("[3].............Salir")

    #Parte 2 Leer la opción del usuario
    opcion = input("Seleccione una opción:")

    #Acciones de cada opción

    if opcion == "1":
        print("Elegiste la opción 1")
    elif opcion == "2":
        print("Elegiste la opción 2")
    elif opcion == "3":
        print("Elegiste la opción 3")
        break
    else:
        print ("Opción inválida, elige de nuevo")