#se necesiyta hacer una ca;lculadora con las operaciones basicas
#utilizando funciones y menu
#suma
#resta
#multiplicar
#dibidir

def sumar_num(a,b):
     suma=a+b
     print("el resultado de la suma es: ",suma)
     
def restar_num(a,b):
     res=a-b
     print("el resultado de la suma es: ",res)
     
def multiplicar_num(a,b):
     multi=a*b
     print("el resultado de la suma es: ",multi)
     
def dividir_num(a,b):
     div=a/b
     print("el resultado de la suma es: ",div)
    1
    \1
def mostrar_menu():
    print("=========Calculadora============")
    print("1.- SUMAR")
    print("2.- RESTAR")
    print("3.- MULTIPLICAR")
    print("4.- DIVIDIR")
while True:
  mostrar_menu()
  opcion=int(input("ingrese una opcion: "))

  num1=float(input("ingrese un valor: "))
  num2=float(input("ingrese el segundo valor: "))
  if opcion==1:
      sumar_num(num1,num2)
      if opcion==2:
            restar_num(num1,num2)
            if opcion==3:
                  multiplicar_num(num1,num2)
                  if opcion==4:
                        dividir_num(num1,num2)
                        if opcion==5:
                             break

    





    

