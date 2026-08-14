#crear una lista de fruta vacia, y añade la cantidad de fruta que quieras
#Introducir y luego agregar o ingresa a la lista de fruta
#y por ultimo elimina las fruta ingresadas

frutas=[]
n=int(input("Cuantas frutas desea ingresar"))
for i in range (n):
    fruta=input("Ingrese la fruta que desee ingresar")
    frutas.append(fruta)

print("La lista de frutas es: ",frutas)

#remove 
eliminar=input("Ingrese la fruta que desee eliminar")
if eliminar in frutas:
    frutas.remove(eliminar)

    print("La lista de frutas es: ",frutas)