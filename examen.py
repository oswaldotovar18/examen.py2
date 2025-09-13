# Nivel Principiante

# 1. Calculadora de Propinas 
costo = float(input("¿Cuál es el costo de la comida? "))
propina = costo * 0.15
total = costo + propina
print(f"El total a pagar es: ${total:.2f}")

# 2. Conversor de Temperatura 
celsius = float(input("Ingresa la temperatura en grados Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C son equivalentes a {fahrenheit}°F")

# 3. Clasificador de Números 
numero = float(input("Ingresa un número: "))
if numero > 0:
    print("El número es positivo.")
elif numero < 0:
    print("El número es negativo.")
else:
    print("El número es cero.")

# 4. Múltiplos de 5 
print("Múltiplos de 5 del 1 al 50:")
for i in range(1, 51):
    if i % 5 == 0:
        print(i)

# 5. Gestor de Lista de Compras 
lista_compras = ["leche", "pan", "huevos", "arroz", "pollo"]
print("Lista de compras original:", lista_compras)
lista_compras.pop(1)  # O del lista_compras[1]
print("Lista de compras modificada:", lista_compras)

# 6. Inversor de Cadenas 
palabra = input("Ingresa una palabra: ")
palabra_invertida = palabra[::-1]
print(f"La palabra al revés es: {palabra_invertida}")

# 7. Tabla de Multiplicar 
numero_tabla = int(input("Ingresa un número para su tabla: "))
print(f"--- Tabla del {numero_tabla} ---")
for i in range(1, 11):
    print(f"{numero_tabla} x {i} = {numero_tabla * i}")

# Nivel Intermedio

# 8. Adivina el Número 
import random
numero_secreto = random.randint(1, 100)
adivinanza = 0
print("¡Adivina el número secreto entre 1 y 100!")
while adivinanza != numero_secreto:
    adivinanza = int(input("Ingresa tu adivinanza: "))
    if adivinanza < numero_secreto:
        print("El número secreto es mayor.")
    elif adivinanza > numero_secreto:
        print("El número secreto es menor.")
    else:
        print(f"¡Felicidades! Adivinaste el número secreto: {numero_secreto}")

# 9. Validador de Contraseña Simple 
contrasena = input("Crea una contraseña (mínimo 8 caracteres): ")
if len(contrasena) >= 8:
    print("Contraseña válida.")
else:
    print("Error: La contraseña debe tener al menos 8 caracteres.")

# 10. Combinador de Diccionarios 
dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}
dict1.update(dict2)
print("Diccionario combinado:", dict1)

# 11. Eliminación de Duplicados 
lista_con_duplicados = [1, 2, 2, 3, 4, 4, 5]
lista_sin_duplicados = list(set(lista_con_duplicados))
print("Lista sin duplicados:", lista_sin_duplicados)

# 12. Calculadora de Potencia 
base = int(input("Ingresa la base: "))
exponente = int(input("Ingresa el exponente: "))
resultado = 1
for _ in range(exponente):
    resultado *= base
print(f"El resultado es: {resultado}")

# 13. Encontrar el Índice 
mi_lista = ['manzana', 'banana', 'cereza', 'uva']
elemento = 'cereza'
if elemento in mi_lista:
    indice = mi_lista.index(elemento)
    print(f"'{elemento}' se encuentra en el índice: {indice}")
else:
    print(f"'{elemento}' no se encuentra en la lista.")

# 14. Diccionario de Información Personal 
datos_personales = {}
datos_personales['nombre'] = input("Ingresa tu nombre: ")
datos_personales['edad'] = input("Ingresa tu edad: ")
print("\n--- Información Personal ---")
for clave, valor in datos_personales.items():
    print(f"{clave.capitalize()}: {valor}")

# Nivel Avanzado

# 15. Suma de una Matriz 
matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
suma_total = 0
for fila in matriz:
    for numero in fila:
        suma_total += numero
print(f"La suma de todos los elementos en la matriz es: {suma_total}")

# 16. Validación de Entrada en Bucle 
while True:
    try:
        num = int(input("Ingresa un número entre 1 y 10: "))
        if 1 <= num <= 10:
            print(f"¡Número válido! Ingresaste: {num}")
            break
        else:
            print("Número fuera de rango.")
    except ValueError:
        print("Entrada no válida.")

# 17. Encontrar el Máximo sin max() 
lista_numeros = [45, 23, 89, 12, 56, 99]
maximo = lista_numeros[0]
for numero in lista_numeros:
    if numero > maximo:
        maximo = numero
print(f"El número más grande de la lista es: {maximo}")

# 18. Palabra más Larga 
frase = "El Python es un lenguaje de programación muy popular"
palabras = frase.split()
palabra_mas_larga = ""
for palabra in palabras:
    if len(palabra) > len(palabra_mas_larga):
        palabra_mas_larga = palabra
print(f"La palabra más larga de la frase es: '{palabra_mas_larga}'")

# 19. Contador de Mayúsculas y Minúsculas Aa
texto = "Este Es Un Ejemplo De Texto para CONTAR Mayusculas y minusculas."
mayusculas = 0
minusculas = 0
for caracter in texto:
    if caracter.isupper():
        mayusculas += 1
    elif caracter.islower():
        minusculas += 1
print(f"Mayúsculas: {mayusculas}, Minúsculas: {minusculas}")

# 20. Registro de Gastos Simple 
gastos = {}
print("--- Registro de Gastos ---")
while True:
    concepto = input("Gasto (o 'salir'): ")
    if concepto.lower() == 'salir':
        break
    try:
        monto = float(input(f"Monto para '{concepto}': "))
        gastos[concepto] = monto
    except ValueError:
        print("Monto no válido.")
        continue
total_gastos = sum(gastos.values())
print(f"\nTotal gastado: ${total_gastos:.2f}")