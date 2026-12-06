while(True): #Valida n
    try:
        n=int(input("Ingrese cantidad de clientes: "))
        if(n>0):
            break
        print("\n\tLa cantidad debe ser mayor a cero")
    except ValueError:
        print("\n\tDebe ser un número entero")
 
cont=0
contMayo=0
totalRecaudado=0 
cantClientes=0

while(cont<n):
    cont+=1

    resp="S" 
    cantChurrasco=0
    totalAPagar=0 
    while(resp=="S"):
        print("\n\n******** Cliente   N° "+str(cont)+"     ********")
        print("""==============================
    [1]-> Churrasco solo 
    [2]-> Churrasco italiano
    [3]-> Churrasco Mayo """)
        while(True):#validando la op
            try:
                op=int(input("   Elija Opción: "))
                if(op>=1 and op<=3):
                    break
                print("\n\tLa opción sólo debe ser 1 , 2 o 3")
            except ValueError:
                print("\n\tDebe ser un número entero")
        while(True):#validando la cantidad
            try:
                cantidad=int(input("Cantidad: "))
                if(cantidad>0):
                    break
                print("\n\tLa cantidad debe ser mayor a 0")
            except ValueError:
                print("\n\tDebe ser un número entero")
        if(op==1):
            valor=4900
        elif(op==2):
            valor=5800
        else:
            valor=5000
        if(op==3):
            contMayo+=cantidad
        pago=valor*cantidad
        totalAPagar+=pago
        cantChurrasco+=cantidad
        while(True):#validando la resp
            resp=input("Desea otro churrasco S/N: ").upper()
            if(resp=="S" or resp=="N"):
                break
            print("\n\tSolo debe ser S o N")
        
        if(resp=="N"):
            print("\n\tDebe cancelar en caja $"+str(totalAPagar))
            totalRecaudado+=totalAPagar

    if(cantChurrasco>4):
        cantClientes+=1    
print("\n\tTotal recaudado: $"+str(totalRecaudado)) 
print("\tCantidad de churrascos Mayo vendidos: "+str(contMayo))
print("\tCantidad de clientes que compraron más de 4 churrascos: "+str(cantClientes))