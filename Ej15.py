contraseña="python123"
cont=3
print("Tiene",cont,"intentos para ingresar la contraseña correcta")
intentos=input("Ingrese la contraseña: ")
while intentos!=contraseña and cont>1:
        print("La contraseña es incorrecta")
        cont=cont-1
        print("Le quedan",cont,"intentos")
        intentos=input("Ingrese la contraseña: ")
if intentos==contraseña:
        print("La contraseña es correcta")
        pares=""
        for n in range(1,11):
            if n%2==0:
                pares+=str(n)+" "
        print("Los números pares del 1 al 10 son: ",pares)
else:
        print("Se ha quedado sin intentos")
        print("ACCESO BLOQUEADO")