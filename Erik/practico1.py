#Ejercicio 1-------------------------------------------------------------------------
ComidaFav = "Tarta de JyQ"
edad = 31
altura = 1.64
mascotas = True

print(ComidaFava)
print(edad)
print(altura)
print(tiene_mascotas)
print(ComidaFav, edad, altura, mascotas)

#Ejercicio 2-------------------------------------------------------------------------
num1 = int(input("Introduce el 1er nro: "))
num2 = int(input("Introduce el 2do nro: "))

suma = num1 + num2
resta = num1 - num2
multiplicacion = (num1 + num2) * 2

print("La suma de ambos nros es:", suma)
print("La resta del 2do nro al primero es:", resta)
print("La suma de ambos, multiplicada por 2 es:", multiplicacion)

#Ejercicio 3-------------------------------------------------------------------------
nombre = input("Ingresa tu nombre: ")
apellido = input("Ingresa tu apellido: ")

print("Tu nombre completo es " + nombre + " " + apellido)

numero_suerte = input("¿Cuál es tu número de la suerte?: ")
#Usando .format
print("Hola {} {}, tu número de la suerte es el {}".format(nombre, apellido, numero_suerte))

#Ejercicio 4-------------------------------------------------------------------------
edad1 = int(input("Introduce la edad de la persona 1: "))
edad2 = int(input("Introduce la edad de la persona 2: "))
edad3 = int(input("Introduce la edad de la persona 3: "))
edad4 = int(input("Introduce la edad de la persona 4: "))

edad_maxima = max(edad1, edad2, edad3, edad4)
edad_minima = min(edad1, edad2, edad3, edad4)

print("Las edades ingresadas son: {}. El mayor tiene {} años y el menor tiene {} años.".format([edad1, edad2, edad3, edad4], max(edad1, edad2, edad3, edad4), min(edad1, edad2, edad3, edad4)))

#Ejercicio 5-------------------------------------------------------------------------
precio = int(input("Ingresa el precio del producto: "))
cantidad = int(input("Ingresa la cantidad de unidades a comprar: "))

total = precio * cantidad

print("El total a pagar es: ${}".format(total))

envio_gratis = total >= 15000
print("¿Te corresponde envío gratis?:", envio_gratis)

peso = float(input("Ingresa tu peso en kilogramos: "))
altura = float(input("Ingresa tu altura en metros: "))

imc = peso / (altura ** 2)

print("Tu Índice de Masa Corporal (IMC) es: {:.2f}".format(imc))

es_saludable = imc < 25
print("¿Es tu IMC saludable (menor a 25)?:", es_saludable)

#Ejercicio 6-------------------------------------------------------------------------
peso = float(input("Ingresa tu peso en kilogramos: "))
altura = float(input("Ingresa tu altura en metros: "))

imc = peso / (altura ** 2)

print("Tu Índice de Masa Corporal (IMC) es: {:.2f}".format(imc))

es_saludable = imc < 25
print("¿Es tu IMC saludable (menor a 25)?:", es_saludable)

#Ejercicio 7-------------------------------------------------------------------------
fahrenheit = int(input("Ingresa la temperatura en grados Fahrenheit: "))
celsius = (fahrenheit - 32) * (5 / 9)

print("La temperatura equivalente en grados Celsius es: {:.2f}°C".format(celsius))

#Ejercicio 8-------------------------------------------------------------------------
libras = int(input("Ingresa la cantidad de libras esterlinas: "))
euros = libras * 1.13

print("{} libras equivalen a {:.2f} euros.".format(libras, euros))

#Ejercicio 9-------------------------------------------------------------------------
libras = float(input("Ingresa la cantidad de libras: "))
tasa_cambio = float(input("Ingresa el tipo de cambio actual de libras a euros: "))

euros = libras * tasa_cambio

print("Representan {:.2f} euros.".format(euros))

#Ejercicio 10-------------------------------------------------------------------------
import random

numero_ganador = random.randint(1, 10)
usuario_num = int(input("Elige un número entero: "))

# Evaluamos condicionales y Easter Eggs
if usuario_num == 666:
    print("¡Has elegido el número de la bestia!")
elif usuario_num == -666:
    print("¡Eres doblemente maligno por ser negativo!")
elif usuario_num == numero_ganador:
    print("¡Has ganado! ¡Adivinaste el número exacto!")
elif usuario_num > 10:
    print("Te has pasado (el número ingresado es mayor a 10).")
elif usuario_num < 1:
    print("Te has quedado corto (el número ingresado es menor a 1).")
else:
    print("No has adivinado el número.")

print("El número ganador era: {}.".format(numero_ganador))

#Ejercicio 11-------------------------------------------------------------------------
edad = int(input("Ingresa tu edad: "))
carnet = input("Ingresa tu tipo de carnet (E, P, F o N): ").strip().upper()

# Condición masiva usando operadores lógicos
if ((25 <= edad <= 35 and carnet == "E") or 
    (edad <= 10) or 
    (edad >= 65 and carnet == "P") or 
    (carnet == "F")):
    print("Se te aplica el descuento")
else:
    print("No se te aplica el descuento")