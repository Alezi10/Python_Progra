salida="salir"
carrito= []
producto=input("Ingrese el producto que desea comprar o escriba salir para finalizar la compra: ")
while producto != salida:
    producto=input("Ingrese el producto que desea comprar o escriba salir para finalizar la compra: ")
    if producto != "salir":
        carrito.append(producto)
    elif producto =="":
        print("Advertencia: No ha ingresado ningun producto")

print("Los productos que ha comprado son: ",carrito)
print("Gracias por su compra!")