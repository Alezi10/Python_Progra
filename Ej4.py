#Crea un algoritmo en py que ingrese 3 notas de cada modulo al final necestio
#tener el promedio final y si el promedio es igual o mayor a 61 aprobo
#El alumno sino reprobo

nota1=float(input("Ingrese la primera nota del alumno: "))
nota2=float(input("Ingrese la segunda nota del alumno: "))
nota3=float(input("Ingrese la tercer nota del alumno: "))

aux=nota1+nota2+nota3
promedio=aux/3

print("EL promedio del estudiante es: ",promedio)
if promedio>=61:
    print("el alumno aprobo")
else:
    print("El alumno reprobo")