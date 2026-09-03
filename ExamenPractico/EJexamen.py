lista=[]
#controller=True
while True:
    producto=input("introduce el producto: ")
    if producto!="no"and producto!="si":
        lista.append(producto)

    instruccion =input("desean salir: (si no)")
    if instruccion=="si":
        break
print("toda la lista de productos es",lista)
