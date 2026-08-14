#Crea una variable con una contraseña (pynthon123) pide al usuario
#que ingrese la clave y siga pidiendo con un bucle while hasta que ingreses 
#La contraseña correcta, termina en bucle cuando aciertes la contraseña
contra="python123"
intentos=input("Ingrese la contraseña: ")
while intentos!=contra:
    
    print("La contraseña es incorrecta")
    intentos=input("Ingrese la contraseña: ")
print("La contraseña es correcta")