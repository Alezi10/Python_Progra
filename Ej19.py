
contactos=[]
eliminar=[]
n=int(input("Cuantos nombres desea ingresar"))
for i in range (n):
    nombre=input("Ingrese los nombres ")
    contactos.append(nombre)
print("Los contactos ingresados son:", contactos)

eliminar=input("Ingrese el nombre que desee eliminar")
if eliminar in contactos:
    contactos.remove(eliminar)
    print("Eliminado correctamente")
else: 
    print("ese contacto no existe")

print("Los contactos ingresados son:", contactos)