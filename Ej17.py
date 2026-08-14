#remove (sacar de la lista)
#pop (Eliminar el ultimo elemento)
#append(añadir un elemento)


edades=[20,80,10,14,11,21,50]
lista_mayor=[]
contmay=0
contmen=0

for i in edades:
    if i>=18:
        contmay=contmay+1
        lista_mayor.append(i)
    else:
        contmen=contmen+1
print("Lista de edades: ",edades)
print("Personas mayores de edad:", contmay)
print("Personas menores de edad:", contmen) 
print("Lista de mayores de edad: ", lista_mayor)