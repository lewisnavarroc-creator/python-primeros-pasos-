"""Realizar un programa en donde le solicite al usuario un numero y el programa identifique lo siguiente:
• Si el numero es positivo 
• Si el numero es negativo 
• Si el numero es neutro."""
#zona de funciones 
def tomar_num():
    print("usuario ingrese el numero")
    numero = int(input())
    return numero
def num_positivo(numero):
    if numero > 0 :
        print("el numero es positivo.")
    elif numero == 0:
        print("el numero es neutro.")
    else:
        print("el numero es negativo.")
        return
#zona de codigo principal
#llamamos las funciones
dato_numero = tomar_num()
num_positivo(dato_numero)