#zona de funciones 
def cantidad_numero():
    print("digite la cantidad de numeros para sumar: ")
    cantidad= int(input())
    return cantidad
def proceso(cantidad):
    suma=0
    for i in range(cantidad):
        mensaje=("digite el numero "+ str(i+1)+":")
        mostrar_mensaje(mensaje)
        numero=int(input())
        suma=suma+numero
        mensaje=("la sumatoria total es: "+str(suma))
    
    return mensaje
    

def mostrar_mensaje(mensaje):
    print(mensaje)

#zona del codigo principal
cantidad= cantidad_numero()
mensaje= proceso(cantidad)
mostrar_mensaje(mensaje)

