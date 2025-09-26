#1) Escribir un programa que solicite la edad del usuario. Si el usuario es mayor de 18 años, 
# deberá mostrar un mensaje en pantalla que diga “Es mayor de edad”. 

edad_mayor = 18
edad_usuario =int(input("ingrese su edad: "))

if edad_mayor <= edad_usuario:
    print ("Usted es mayor de edad")

else:
    print ("Usted es menor de edad")
    
#-----------------------------------------------------------

#2) Escribir un programa que solicite su nota al usuario. Si la nota es mayor o igual a 6, deberá 
# mostrar por pantalla un mensaje que diga “Aprobado”; en caso contrario deberá mostrar el 
# mensaje “Desaprobado”. 


aprobado = 6
nota_usuario =int(input("ingrese su nota: "))

if aprobado <= nota_usuario:
    print ("Usted esta aprobado")

else:
    print ("Usted a desaprobado")
    
#------------------------------------------------------------

# 3) Escribir un programa que permita ingresar solo números pares. Si el usuario ingresa un 
# número par, imprimir por en pantalla el mensaje "Ha ingresado un número par"; en caso 
# contrario, imprimir por pantalla "Por favor, ingrese un número par". Nota: investigar el uso del 
# operador de módulo (%) en Python para evaluar si un número es par o impar. 

numero_usuario =int(input("un numero par: "))

if (numero_usuario % 2) == 0 :
    print ("Ha ingresado un número par")

else:
    print ("Por favor, ingrese un número par")
    
#-----------------------------------------------------------

# 4) Escribir un programa que solicite al usuario su edad e imprima por pantalla a cuál de las 
# siguientes categorías pertenece: 
# ● Niño/a: menor de 12 años. 
# ● Adolescente: mayor o igual que 12 años y menor que 18 años. 
# ● Adulto/a joven: mayor o igual que 18 años y menor que 30 años. 
# ● Adulto/a: mayor o igual que 30 años. 

edad_usuario1 = int(input("ingrese su edad: "))

if edad_usuario1 < 12 :
    print ("usted es un niño")

elif edad_usuario1 <= 12 and edad_usuario1 < 18 :
    print("usted es un adolecente")

elif edad_usuario1 <= 18 and edad_usuario1 < 30 :
    print("usted es un adulto joven")

elif edad_usuario1 <= 30:
    print("usted es un adulto")

#-----------------------------------------------------------

# 5) Escribir un programa que permita introducir contraseñas de entre 8 y 14 caracteres 
# (incluyendo 8 y 14). Si el usuario ingresa una contraseña de longitud adecuada, imprimir por en 
# pantalla el mensaje "Ha ingresado una contraseña correcta"; en caso contrario, imprimir por 
# pantalla "Por favor, ingrese una contraseña de entre 8 y 14 caracteres". Nota: investigue el uso 
# de la función len() en Python para evaluar la cantidad de elementos que tiene un iterable tal 
# como una lista o un string.     

contraseña = input("Ingrese una contraseña: ")

if 8 <= len(contraseña) <= 14:
    print("Ha ingresado una contraseña correcta")

else:
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")

#------------------------------------------------------------

# 6)escribir un programa que tome la lista 
# numeros_aleatorios, calcule su moda, su mediana y su media y las compare para determinar si 
# hay sesgo positivo, negativo o no hay sesgo. Imprimir el resultado por pantalla. 
# Definir la lista numeros_aleatorios de la siguiente forma: 

import random
from statistics import mode, median, mean
numeros_aleatorios = [random.randint(1,100) for i in range(50)]
mean = mean (numeros_aleatorios)
median = median (numeros_aleatorios)
mode = mode (numeros_aleatorios)

if mean > median > mode :
    print("Sesgo positivo o a la derecha")

elif mean < median :
    print("Sesgo negativo o a la izquierda")
    
else:
    print ("Sin sesgo")

#-----------------------------------------------------------

# 7) Escribir un programa que solicite una frase o palabra al usuario. Si el string ingresado 
# termina con vocal, añadir un signo de exclamación al final e imprimir el string resultante por 
# pantalla; en caso contrario, dejar el string tal cual lo ingresó el usuario e imprimirlo por 
# pantalla.

texto = input("Ingrese una frase o palabra: ")

if texto[-1] in "aeiou":
    texto = texto + "!"

print(texto)

#------------------------------------------------------------

#8) Escribir un programa que solicite al usuario que ingrese su nombre y el número 1, 2 o 3 
#dependiendo de la opción que desee:

nombre = input("ingrese su nombre: ")

print("elija una opción:")
print("1 - mostrar en mayúsculas")
print("2 - mostrar en minúsculas")
print("3 - mostrar con la primera letra mayúscula")

opcion = input("ingrese 1, 2 o 3: ")

if opcion == "1":
    print(nombre.upper())
elif opcion == "2":
    print(nombre.lower())
elif opcion == "3":
    print(nombre.title())

#----------------------------------------------------------

# 9) Escribir un programa que pida al usuario la magnitud de un terremoto, clasifique la 
# magnitud en una de las siguientes categorías según la escala de Richter e imprima el resultado 
# por pantalla: 

magnitud = float(input("ingrese la magnitud del terremoto (escala Richter): "))

if magnitud < 3:
    print("Muy leve (imperceptible)")

elif 3 <= magnitud < 4:
    print("Leve (ligeramente perceptible)")

elif 4 <= magnitud < 5:
    print("Moderado (sentido por personas, pero generalmente no causa daños)")

elif 5 <= magnitud < 6:
    print("Fuerte (puede causar daños en estructuras débiles)")

elif 6 <= magnitud < 7:
    print("Muy fuerte (puede causar daños significativos)")

else:
    print("Extremo (puede causar graves daños a gran escala)")

#----------------------------------------------------------------

# 10) Escribir un programa que pregunte al usuario en cuál hemisferio se encuentra (N/S), qué mes 
# del año es y qué día es. El programa deberá utilizar esa información para imprimir por pantalla 
# si el usuario se encuentra en otoño, invierno, primavera o verano.

hemisferio = input("Ingrese el hemisferio (n/s): ")
mes = int(input("Ingrese el mes (1-12): "))
dia = int(input("Ingrese el día del mes: "))

if (mes == 12 and dia >= 21) or (mes in [1, 2]) or (mes == 3 and dia <= 20):
    estacion_norte = "Invierno"
    estacion_sur = "Verano"

elif (mes == 3 and dia >= 21) or (mes in [4, 5]) or (mes == 6 and dia <= 20):
    estacion_norte = "Primavera"
    estacion_sur = "Otoño"

elif (mes == 6 and dia >= 21) or (mes in [7, 8]) or (mes == 9 and dia <= 20):
    estacion_norte = "Verano"
    estacion_sur = "Invierno"

elif (mes == 9 and dia >= 21) or (mes in [10, 11]) or (mes == 12 and dia <= 20):
    estacion_norte = "Otoño"
    estacion_sur = "Primavera"

if hemisferio == "n":
    print(f"En el hemisferio norte es {estacion_norte}.")
elif hemisferio == "s":
    print(f"En el hemisferio sur es {estacion_sur}.")