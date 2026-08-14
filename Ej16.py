productos=[]
precios=[]
opcion=0
while opcion!=3:
    print("1 Agregar producto")
    print("2 Mostrar productos")
    print("3 Salir")
    opcion=int(input("Ingrese una opción: "))
    if opcion==1:
        producto=input("Ingrese el nombre del producto: ")
        precio=float(input("Ingrese el precio del producto: "))
        if precio<0:
            print("El precio debe ser mayor a 0")
        else: 
            productos.append(producto)
            precios.append(precio)
            print("Producto agregado correctamente")
    elif opcion==2:
        print("Pedido actual")
        for i in range(len(productos)):
            print("Producto:",productos[i],"Precio:",precios[i])
    elif opcion==3:
        print("Gracias por comprar hasta luego")
    else:
        print("Opción inválida intente nuevamente")