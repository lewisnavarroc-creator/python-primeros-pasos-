#numero par o impar 
def num1():
    print("usuario ingrese el numero: ")
    numero=int(input())
    return numero

def mayor_menor(numero):#llamamos los argumentos
    while numero!=0:
        numero=num1()
        if numero%2==0:
            mensaje=("el numero es par")
            mostrar_mensaje(mensaje)
        else:
            mensaje=("el numero es impar")
            mostrar_mensaje(mensaje)
    return mensaje
        
def mostrar_mensaje(mensaje):
    print(mensaje)
    

#zona de codigo principal
numero=1
mensaje= mayor_menor(numero)
