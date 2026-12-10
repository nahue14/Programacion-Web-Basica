#LOS ANTERIORES EJERCICIOS LOS HICIMOS EN CLASE Y ESTAN REPETIDOS DEL PRACT 1
#Ejercicio 4--------------------------------------------------------------------------------------------------------------------------
import random
# 1. Generar número ganador entre 1 y 10
numero_ganador = random.randint(1, 10)

# 2. Solicitar al usuario que elija un número
usuario_num = int(input("Elige un número: "))

# 3. Condicionales independientes para evaluar la entrada y trampas
if usuario_num == numero_ganador:
    print("¡Has ganado!")

if usuario_num > 10:
    print("Te has pasado del límite")

if usuario_num < 1:
    print("Te has quedado corto")

if usuario_num == 666:
    print("Has elegido el número de la bestia")

if usuario_num == -666:
    print("Eres doblemente maligno por ser negativo")

# 4. Imprimir siempre el número ganador usando .format()
print("El número ganador era: {}".format(numero_ganador))

#Ejercicio 5--------------------------------------------------------------------------------------------------------------------------
print("=======================================")
print("  BIENVENIDO AL TEST DE PERSONALIDAD")
print("=" * 39)

puntuacion = 0

# Pregunta 1
p1 = input("Pregunta 1: ¿Prefieres la aventura (A), la tranquilidad (B) o el misterio (C)?: ").strip().upper()
if p1 == "A":
    puntuacion += 10
elif p1 == "B":
    puntuacion += 5
elif p1 == "C":
    puntuacion += 0
else:
    print("Las opciones posibles son A, B y C")
    exit()

# Pregunta 2
p2 = input("Pregunta 2: ¿Trabajas mejor en equipo (A), solo (B) o depende (C)?: ").strip().upper()
if p2 == "A":
    puntuacion += 10
elif p2 == "B":
    puntuacion += 5
elif p2 == "C":
    puntuacion += 0
else:
    print("Las opciones posibles son A, B y C")
    exit()

# Pregunta 3
p3 = input("Pregunta 3: ¿Qué valoras más: la lealtad (A), la inteligencia (B) o la fuerza (C)?: ").strip().upper()
if p3 == "A":
    puntuacion += 10
elif p3 == "B":
    puntuacion += 5
elif p3 == "C":
    puntuacion += 0
else:
    print("Las opciones posibles son A, B y C")
    exit()

# Evaluación final
if puntuacion > 25:
    print("¡Perfil aventurero y líder destacado! Puntuación total: {}.".format(puntuacion))
elif puntuacion > 15:
    print("¡Perfil equilibrado y analítico! Puntuación total: {}.".format(puntuacion))
else:
    print("¡Perfil tranquilo y reservado! Puntuación total: {}.".format(puntuacion))

#Ejercicio 6--------------------------------------------------------------------------------------------------------------------------
dolar_euro = 0.92
libra_euro = 1.17
euro_dolar = 1.09
euro_libra = 0.85

print("¿Qué desea hacer?")
print("A. Convertir Dólares a Euros")
print("B. Convertir Libras a Euros")
print("C. Convertir Euros a Dólares")
print("D. Convertir Euros a Libras")

opcion = input("Elija una opción (A, B, C, D): ").strip().upper()

pregunta_monto = "Ingrese la cantidad de dinero a convertir: "

if opcion == "A":
    cantidad = float(input(pregunta_monto))
    resultado = cantidad * dolar_euro
    print("{} dólares equivalen a {:.2f} euros.".format(cantidad, resultado))
elif opcion == "B":
    cantidad = float(input(pregunta_monto))
    resultado = cantidad * libra_euro
    print("{} libras equivalen a {:.2f} euros.".format(cantidad, resultado))
elif opcion == "C":
    cantidad = float(input(pregunta_monto))
    resultado = cantidad * euro_dolar
    print("{} euros equivalen a {:.2f} dólares.".format(cantidad, resultado))
elif opcion == "D":
    cantidad = float(input(pregunta_monto))
    resultado = cantidad * euro_libra
    print("{} euros equivalen a {:.2f} libras.".format(cantidad, resultado))
else:
    print("Opción no válida. Por favor, reinicie el programa y elija una opción correcta.")

#Ejercicio 7--------------------------------------------------------------------------------------------------------------------------
# 1. Variable inicial
movil_ideal = "Ninguno"

# 2. Preguntar preferencia de sistema operativo
sistema = input("¿Prefieres iOS (I) o Android (A)?: ")

# 3. Rama iOS
if sistema == "I":
    dinero = input("¿Tienes dinero? (S/N): ")
    if dinero == "S":
        movil_ideal = "Iphone Ultra Pro Max"
    else:
        movil_ideal = "Iphone usado"

# 4. Rama Android
elif sistema == "A":
    dinero = input("¿Tienes dinero? (S/N): ")
    if dinero == "N":
        movil_ideal = "TCL"
    else:
        camara = input("¿Te importa la cámara? (S/N): ")
        if camara == "S":
            movil_ideal = "Xiaomi"
        else:
            movil_ideal = "Samsung"

# 5. Imprimir resultado final
print("Tu móvil ideal es " + movil_ideal)

#Ejercicio 8--------------------------------------------------------------------------------------------------------------------------
# 1. Solicitar dos números enteros
a = int(input("Ingrese el primer número (a): "))
b = int(input("Ingrese el segundo número (b): "))

# 2 y 3. Evaluar si a es estrictamente mayor que b y asignar
if a > b:
    may = a
else:
    # 4. Si no es mayor, asignar b
    may = b

# 5. Imprimir el resultado final
print('El mayor es:', may)

#Ejercicio 9--------------------------------------------------------------------------------------------------------------------------
# 1. Solicitar y convertir número de opción
opcion = int(input("Ingrese un número de opción: "))

# 2 y 3. Usar conector or para evaluar 1, 3 o 5
if opcion == 1 or opcion == 3 or opcion == 5:
    print('Opción correcta')
else:
    # 4. Cualquier otro número
    print('Opción incorrecta')

#Ejercicio 10--------------------------------------------------------------------------------------------------------------------------
# 1. Solicitar sueldo y antigüedad
sueldo = float(input("Ingrese su sueldo: "))
antiguedad = int(input("Ingrese su antigüedad laboral (en años): "))

# 2 y 3. Evaluar reglas con and
if sueldo > 15000 and antiguedad >= 10:
    print('Crédito concedido')
else:
    # 4. Si falla alguna condición
    print('Crédito rechazado')

#Ejercicio 11--------------------------------------------------------------------------------------------------------------------------
print ("El 1ro es el mayor de todos")
n1 = int(input("Ingresa el 1er nro = "))
n2 = int(input("Ingresa el 2do nro = "))
n3 = int(input("Ingresa el 3er nro = "))
if n1 > n2 and n1 > n3:
    mensaje = "el 1ro es el mayor"
else:
    mensaje = "el 1ro no es el mayor"
print("Conclusión: ", mensaje)

#Ejercicio 12--------------------------------------------------------------------------------------------------------------------------
import random

print("Te despiertas en una mazmorra oscura y fría. Frente a ti hay dos caminos.")
camino = input("¿Deseas tomar el camino A o el camino B?: ").strip().upper()

tiene_palo = False

if camino == "A":
    print("Entras a un pasillo silencioso y húmedo. En el suelo encuentras un viejo palo de madera.")
    recoger = input("¿Deseas recoger el palo? (S/N): ").strip().upper()
    if recoger == "S":
        tiene_palo = True
        print("Has guardado el palo en tu inventario.")
    else:
        print("Decides ignorarlo y sigues adelante.")
    
    print("Llegas a una puerta pesada de roble con una cerradura extraña.")
    if tiene_palo:
        print("Usas el palo como palanca para forzar la cerradura y logras escapar con éxito. ¡Has ganado!")
    else:
        print("Intentas abrir la puerta con las manos pero es imposible. Te quedas atrapado para siempre. Fin del juego.")

elif camino == "B":
    print("Entras a una sala iluminada por antorchas parpadeantes. Un guardia esqueleto te bloquea el paso.")
    print("El guardia te dice: 'Para pasar, debes responder correctamente a mi desafío matemático.'")
    
    num_azar = random.randint(2, 9)
    resultado_correcto = 13 * num_azar
    
    respuesta_usuario = int(input("¿Cuánto es 13 multiplicado por {}?: ".format(num_azar)))
    
    if respuesta_usuario == resultado_correcto:
        print("El guardia se sorprende por tu agilidad mental y te permite cruzar el puente hacia la libertad. ¡Has ganado!")
    else:
        print("¡Respuesta incorrecta! El guardia te ataca con su espada y caes derrotado. Fin del juego.")
else:
    print("Has elegido un camino que no existe y te has perdido en la oscuridad eterna...")

#Ejercicio 13--------------------------------------------------------------------------------------------------------------------------
    kilometraje = int(input("Ingrese el kilometraje recorrido: "))

if kilometraje <= 300:
    monto = 500
else:
    excedente = kilometraje - 300
    if kilometraje <= 1000:
        monto = 500 + 3 * excedente
    else:
        monto = 500 + 1.5 * excedente

print('El importe a pagar es:', monto)

#Ejercicio 14--------------------------------------------------------------------------------------------------------------------------
import random

# 2. Vida inicial
vida_pikachu = 80
vida_squirtle = 90

# 3. Bucle principal del combate
while vida_pikachu > 0 and vida_squirtle > 0:
    print("\n--- NUEVO TURNO ---")
    print("Vida Pikachu: {} | Vida Squirtle: {}".format(vida_pikachu, vida_squirtle))
    
    # 4. Turno de Pikachu (Automático)
    ataque_pika = randint(1, 2)
    if ataque_pika == 1:
        vida_squirtle -= 10
        print("Pikachu usa Bola Voltio (-10 a Squirtle)")
    else:
        vida_squirtle -= 11
        print("Pikachu usa Trueno (-11 a Squirtle)")
    
    # Verificar si Squirtle sigue con vida antes de su turno
    if vida_squirtle <= 0:
        break

    # 5 y 6. Turno de Squirtle con validación (El Guardia Insistente)
    print("\nTu turno (Squirtle):")
    ataque_squirtle = input("¿Qué ataque deseas realizar? (P: Placaje, A: Agua, B: Burbuja): ")
    
    while ataque_squirtle != "P" and ataque_squirtle != "A" and ataque_squirtle != "B":
        print("Opción inválida.")
        ataque_squirtle = input("Por favor, elige un ataque válido (P, A o B): ")
    
    # 7. Aplicar daño de Squirtle
    if ataque_squirtle == "P":
        vida_pikachu -= 9
        print("Squirtle usa Placaje (-9 a Pikachu)")
    elif ataque_squirtle == "A":
        vida_pikachu -= 12
        print("Squirtle usa Pistola Agua (-12 a Pikachu)")
    elif ataque_squirtle == "B":
        vida_pikachu -= 8
        print("Squirtle usa Burbuja (-8 a Pikachu)")

# 8. Fuera del bucle principal, revisar quién ganó
print("\n=== FIN DEL COMBATE ===")
if vida_pikachu > 0:
    print("¡Pikachu ha ganado la batalla!")
else:
    print("¡Squirtle ha ganado la batalla!")