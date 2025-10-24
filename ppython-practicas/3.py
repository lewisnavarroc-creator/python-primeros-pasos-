def menu():
        print("digite la letra 'A' para actualizar el sistema ")
        print("digite la letra 'E' para eliminar del catalogo")
        print("digite la letra 'C' para crear productos")
        print("gigite la letra 'S' para salir del programa")
        letra= str(input("usuario ingrese la opcion: "))
        return letra
    
def segun_letra(letra):
    while True:
        letra=menu()
        if letra =="S" or letra=="s":
            proceso=("finalizo con exito \n")
            break
        else:
            proceso=("sigues dentro del menu")
    return proceso

def arrojar(proceso):
     print(proceso)

#zona de codigo principal
letra=0
proceso= segun_letra(letra)
arrojar(proceso)
print("EL DO-WHILE A FINALIZADO \n")


       