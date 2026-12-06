#Pedir contraseñas hasta que el usuario escriba "1234"

while True:
    password = input("Ingrese la contraseña:")
    if password == "1234":
        print("Contraseña Correcta")
        break
    else:
        print ("Contraseña errada, intente de nuevo")

