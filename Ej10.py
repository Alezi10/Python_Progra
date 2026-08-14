#Tienes una lista con las notas finales de un grupo de estudiantes 
#Donde se aprueba con 51 o mas
#Escribe un programa de recorra la lista y determine
#cuantos estudiantes aprobaron
#cuantos estudiantes reprobaron
#suma de todos los estudiantes aprobados para calcular el promedio

notas=[45,60,90,50,80,65]

aprobados=0
reprobados=0
suma_aprobados=0

for i in notas:
    if i>=51:
        aprobados=aprobados+1
        suma_aprobados=suma_aprobados+i
    else:
        reprobados=reprobados+1
promedio=suma_aprobados/aprobados
print("el numero de estudiantes aprobados son :",aprobados)

print("el numero de estudiantes reprobados son :",reprobados)
print("El promedio de notas de los estudiantes aprobados es: ",promedio)