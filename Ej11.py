#1 solicitar al usuario su peso en kilogramos y su estatura en metros
#2 Calcular el IMC utilizando la formula IMC=peso/altura 2
#MOstrr el IMC
#

peso=float(input("Ingrese el peso de la persona"))
altura=float(input("Ingrese la altura de la persona"))

IMC=peso//(altura**2)
if IMC<18.5:
    print("La persona esta con bajo peso")
elif IMC>=18.5 and IMC<25.0:
    print("peso normal")
elif IMC>=25.0 and IMC<30:
    print("sobrepeso")
elif IMC>=30:
    print("Obesidad")
print("El resultado de IMC es: ",IMC)
