# TP1 - Estructuras Secuenciales
# Alumno: Gianluca Franceschi


# Ejercicio 1
print("Ejercicio 1:")
print("Hola Mundo!")
print("-" * 40)

# Ejercicio 2
print("Ejercicio 2:")
nombre = input("Ingrese su nombre: ")
print("Hola", nombre + "!")
print("-" * 40)

# Ejercicio 3
print("Ejercicio 3:")
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
edad = int(input("Ingrese su edad: "))
lugar = input("Ingrese su lugar de residencia: ")
print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {lugar}.")
print("-" * 40)

# Ejercicio 4
import math
print("Ejercicio 4:")
radio = float(input("Ingrese el radio del círculo: "))
area = math.pi * radio ** 2
perimetro = 2 * math.pi * radio
print(f"Área: {area:.2f}")
print(f"Perímetro: {perimetro:.2f}")
print("-" * 40)

# Ejercicio 5
print("Ejercicio 5:")
segundos = int(input("Ingrese una cantidad de segundos: "))
horas = segundos / 3600
print(f"{segundos} segundos equivalen a {horas:.2f} horas.")
print("-" * 40)

# Ejercicio 6
print("Ejercicio 6:")
numero = int(input("Ingrese un número: "))
print(f"Tabla de multiplicar del {numero}:")
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
print("-" * 40)

# Ejercicio 7
print("Ejercicio 7:")
num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número (distinto de 0): "))
suma = num1 + num2
resta = num1 - num2
multiplicacion = num1 * num2
if num2 != 0:
    division = num1 / num2
    print(f"Suma: {suma}")
    print(f"Resta: {resta}")
    print(f"Multiplicación: {multiplicacion}")
    print(f"División: {division:.2f}")
else:
    print("No se puede dividir por 0.")
print("-" * 40)

# Ejercicio 8
print("Ejercicio 8:")
peso = float(input("Ingrese su peso en kilogramos: "))
altura = float(input("Ingrese su altura en metros: "))
imc = peso / (altura ** 2)
print(f"Su índice de masa corporal (IMC) es: {imc:.2f}")
print("-" * 40)

# Ejercicio 9
print("Ejercicio 9:")
celsius = float(input("Ingrese la temperatura en grados Celsius: "))
fahrenheit = (9 / 5) * celsius + 32
print(f"{celsius}°C equivalen a {fahrenheit:.2f}°F")
print("-" * 40)

# Ejercicio 10
print("Ejercicio 10:")
num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))
num3 = float(input("Ingrese el tercer número: "))
promedio = (num1 + num2 + num3) / 3
print(f"El promedio de los tres números es: {promedio:.2f}")
print("-" * 40)
