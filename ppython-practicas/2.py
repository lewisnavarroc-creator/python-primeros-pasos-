#zona de funciones
def tomar_nombre(): #creamos la funcion     
    print("escriba el nombre del usuario")
    nombre_usuario = input()
    return nombre_usuario #return, returnamos la variable

def tomar_apellido(): #creamos la segunda funcion
    print("escriba el apellido del usuario")
    apellido_usuario = input()#creamos la variable
    return apellido_usuario #retornamos la variable

def tomar_edad(): #creamos la tercera funcion
    edad_usuario = int(input("escriba la edad del cliente")) #int significa que la edad es de clase entero
    return edad_usuario #retornamos la variable
def imprimir_info(dato_nombre, dato_edad, dato_apellido): #creamos la cuarta funcion donde vamos a imprimir los datos del usuario
    print(f"nombre: {dato_nombre} - apellido: {dato_apellido} - edad: {dato_edad}")
    
#zona del codigo principal
#llamamos las funciones
dato_nombre = tomar_nombre()
dato_apellido = tomar_apellido()
dato_edad = tomar_edad()
imprimir_info(dato_nombre, dato_edad, dato_apellido)
