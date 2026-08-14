#pide un numero al usuario y genera su tabla de multiplicar 
#del 1 al 10

num=int(input("Ingrese un numero"))

for i in range(1,11,1):
    resultado=num*i   
    print(num,"x",i,"=",resultado)