#EJEMPLO DE EXCEPCIONES:

#Validación de un número
#try:
#    n = int(input("ingrese un número:"))
#    print("Número ingresado:",n)
#except ValueError:
#    print("Número no válido")


#División por cero
try:
    a = int(input("ingrese un número A:"))
    b = int(input("ingrese un número B:"))
    print("La división de A/B es:",a/b)
except ZeroDivisionError:
    print("Error: División por 0 no permitida")
except ValueError:
    print("Error: Debe ingresar números enteros")

#Validación de datos incompatibles
#try:
#    p = input("ingrese su nombre:")
#    n = int(input("ingrese su edad:"))
#    total = p+n    
#except TypeError:
##     print("Está sumando datos incompatibles")

