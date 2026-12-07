# =====================================================
# TUMBABURROS PYTHON PARA PRINCIPIANTES
# Autor: Felix Lira
# =====================================================

# =====================================================
# REGLA RAPIDA PARA UN PRINCIPIANTE
# =====================================================

# ¿Necesito guardar un unico dato?
# → Variable

# ¿Necesito guardar varios datos?
# → Lista

# ¿Necesito asociar nombre-valor?
# → Diccionario

# ¿Necesito repetir tareas?
# → For o While

# ¿Necesito tomar decisiones?
# → If

# ¿Necesito reutilizar codigo?
# → Funcion (def)

# ¿Necesito organizar entidades complejas?
# → Clase (class)

# ¿Necesito analizar datos?
# → Pandas

# ¿Necesito evitar errores?
# → Try / Except

# =====================================================
# VARIABLES
# =====================================================
     # QUE SON:
     # Espacios en memoria donde se almacena informacion.
     # PARA QUE SIRVEN:
     # Guardar datos para utilizarlos posteriormente.
     # CUANDO USARLAS:
     # Cada vez que necesites almacenar informacion.

nombre = "Carlos"
edad = 25
altura = 1.75
activo = True

# =====================================================
# TIPOS DE DATOS
# =====================================================

     # str (Texto)
     # PARA QUE SIRVE:
     # Almacenar palabras, frases o caracteres.

nombre = "Carlos"

# Ejemplos:
# nombres
# correos
# direcciones
# mensajes

     # int (Numero entero)
     # PARA QUE SIRVE:
     # Guardar numeros sin decimales.

edad = 30

# Ejemplos:
# edad
# cantidad de productos
# numero de clientes

     # float (Numero decimal)
     # PARA QUE SIRVE:
     # Trabajar con precios, porcentajes o mediciones.

precio = 99.99

     # bool (Verdadero/Falso)
     # PARA QUE SIRVE:
     # Representar estados o condiciones.

activo = True

# Ejemplos:
# usuario conectado
# producto disponible
# pago realizado

     # type()
     # QUE ES:
     # Funcion que identifica el tipo de dato.
     # PARA QUE SIRVE:
     # Verificar si una variable es texto, entero,
     # decimal, lista, etc.

texto = "Hola Mundo"

print(type(texto))

# =====================================================
# SIMBOLOS MAS IMPORTANTES
# =====================================================

     # () Parentesis
     # Se utilizan para llamar funciones, agrupar operaciones
     # y definir tuplas.

print("Hola")

     # [] Corchetes
     # Se utilizan principalmente para listas.

frutas = ["manzana", "pera", "uva"]

     # {} Llaves
     # Se utilizan para diccionarios y sets.

persona = {
    "nombre": "Luis",
    "edad": 30
}

     # "" Comillas dobles y '' Comillas simples
     # Delimitan textos.

nombre = "Pedro"

# =====================================================
# LISTAS []
# =====================================================

     # QUE SON:
     # Colecciones ordenadas de elementos.
     # PARA QUE SIRVEN:
     # Guardar multiples valores dentro de una sola variable.
     # CUANDO USARLAS:
     # Cuando tengas varios datos similares.

frutas = ["manzana", "pera", "uva"]

# ejemplos:
# lista de clientes
# lista de ventas
# lista de productos

print(frutas[0])

     # Agregar elemento

frutas.append("mango")

     # Eliminar elemento

frutas.remove("pera")

     # Cantidad de elementos

print(len(frutas))

# =====================================================
# TUPLAS ()
# =====================================================
     
     # QUE SON:
     # Listas que no pueden modificarse.
     # PARA QUE SIRVEN:
     # Proteger informacion que no debe cambiar.
     # CUANDO USARLAS:
         # Coordenadas
         # Fechas
         # Configuraciones fijas

coordenadas = (10,20)

print(coordenadas[0])

# =====================================================
# DICCIONARIOS {}
# =====================================================

     # QUE SON:
     # Colecciones de pares clave-valor.
     # PARA QUE SIRVEN:
     # Relacionar informacion.
     # CUANDO USARLOS:
     # Cuando cada dato tiene un nombre asociado.

persona = {
    "nombre": "Carlos",
    "edad": 35,
    "pais": "Mexico"
}

# Muy util para:
# APIs
# JSON
# Configuraciones
# Datos de clientes

print(persona["nombre"])

persona["profesion"] = "Analista"

# =====================================================
# SETS {}
# =====================================================

     # QUE SON:
     # Colecciones sin elementos repetidos.
     # PARA QUE SIRVEN:
     # Eliminar duplicados.
     # CUANDO USARLOS:
     # Validacion de registros.
     # Limpieza de datos.

numeros = {1,2,3,3,4,4}

print(numeros)

# Resultado:
# {1,2,3,4}

# =====================================================
# print()
# =====================================================

     # QUE ES:
     # Funcion que muestra informacion en pantalla.
     # PARA QUE SIRVE:
     # Ver resultados, mensajes o el valor de variables.
     # CUANDO USARLO:
     # Siempre que quieras comprobar qua esta haciendo tu codigo.

nombre = "Carlos"

print(nombre)

# Resultado:
# Carlos

# =====================================================
# input()
# =====================================================

     # QUE ES:
     # Permite al usuario introducir datos.
     # PARA QUE SIRVE:
     # Hacer programas interactivos.
     # CUANDO USARLO:
         # Formularios
         # Encuestas
         # Menus

nombre = input("Ingresa tu nombre: ")

# =====================================================
# len()
# =====================================================

     # QUE ES:
     # Funcion para contar elementos.
     # PARA QUE SIRVE:
     # Saber el tamano de una lista o texto.
     # CUANDO USARLA:
         # Validacion de datos.
         # Conteos(asi sean conteos de caracteres)

print(len("Python"))

# Resultado:
# 6

# =====================================================
# max()
# =====================================================

     # PARA QUE SIRVE:
     # Obtener el mayor valor.

print(max(10,50,30))

# =====================================================
# min()
# =====================================================

     # PARA QUE SIRVE:
     # Obtener el menor valor.

print(min(10,50,30))

# =====================================================
# sum()
# =====================================================

     # PARA QUE SIRVE:
     # Sumar elementos numericos.

print(sum([10,20,30]))

# =====================================================
# round()
# =====================================================

     # PARA QUE SIRVE:
     # Redondear numeros.

print(round(3.75))

# =====================================================
# CONVERSION DE DATOS
# =====================================================

     # str()
     # Convertir a texto.

edad = str(30)

     # int()
     # Convertir a entero.

numero = int("50")

     # float()
     # Convertir a decimal.

precio = float("99.99")

     # bool()
     # Convertir a verdadero o falso.

activo = bool(1)

# =====================================================
# OPERADORES MATEMATICOS
# =====================================================

     # PARA QUE SIRVEN:
     # Realizar calculos matematicos.

a = 10
b = 3

print(a + b)      # suma
print(a - b)      # resta
print(a * b)      # multiplicacion
print(a / b)      # division
print(a // b)     # division entera
print(a % b)      # residuo
print(a ** b)     # potencia

# =====================================================
# OPERADORES DE COMPARACION
# =====================================================

     # PARA QUE SIRVEN:
     # Comparar valores y obtener True o False.

print(5 == 5)
print(5 != 3)
print(5 > 3)
print(5 < 3)
print(5 >= 3)
print(5 <= 3)

# =====================================================
# OPERADORES LOGICOS
# =====================================================

     # and
     # Todas las condiciones deben cumplirse.

edad = 25

print(edad > 18 and edad < 30)

     # or
     # Basta con una condicion verdadera.

print(edad < 18 or edad > 20)

     # not
     # Invierte el resultado.

print(not True)

# =====================================================
# if
# =====================================================

     # QUE ES:
     # Estructura de decision.
     # PARA QUE SIRVE:
     # Ejecutar codigo solo si se cumple una condicion.
     # CUANDO USARLO:
         # Validaciones.
         # Reglas de negocio.
         # Permisos.

edad = 20

if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")

# =====================================================
# if / elif / else
# =====================================================

edad = 65

if edad > 60:
    print("Adulto mayor")

elif edad >= 18:
    print("Adulto")

else:
    print("Menor")

# =====================================================
# for
# =====================================================

     # QUE ES:
     # Bucle que recorre elementos.
     # PARA QUE SIRVE:
     # Repetir tareas.
     # CUANDO USARLO:
     # Procesar listas.
     # Leer archivos.
     # Analizar datos.

for fruta in ["manzana", "pera", "uva"]:
    print(fruta)

# =====================================================
# range()
# =====================================================

      # PARA QUE SIRVE:
    # Generar secuencias numericas.

for numero in range(5):
    print(numero)

# Resultado:
# 0 1 2 3 4

# =====================================================
# enumerate()
# =====================================================

     # PARA QUE SIRVE:
     # Obtener indice y valor simultaneamente.

frutas = ["manzana", "pera", "uva"]

for indice, fruta in enumerate(frutas):
    print(indice, fruta)

# =====================================================
# zip()
# =====================================================

     # PARA QUE SIRVE:
     # Unir varias listas.

nombres = ["Ana", "Luis", "Pedro"]
edades = [20, 30, 40]

for nombre, edad in zip(nombres, edades):
    print(nombre, edad)

# =====================================================
# while
# =====================================================

     # QUE ES:
     # Bucle basado en condicion.
     # PARA QUE SIRVE:
     # Repetir mientras algo sea verdadero.
     # CUANDO USARLO:
         # Menus.
         # Juegos.
         # Automatizaciones.

contador = 1

while contador <= 5:
    print(contador)
    contador += 1

# =====================================================
# break
# =====================================================

     # PARA QUE SIRVE:
     # Detener un bucle inmediatamente.

for numero in range(10):

    if numero == 5:
        break

    print(numero)

# =====================================================
# continue
# =====================================================

     # PARA QUE SIRVE:
     # Saltar una iteracion.

for numero in range(5):

    if numero == 2:
        continue

    print(numero)

# =====================================================
# in
# =====================================================

     # PARA QUE SIRVE:
     # Verificar si un elemento existe.

frutas = ["manzana","pera","uva"]

if "pera" in frutas:
    print("Si existe")

# =====================================================
# FUNCIONES (def)
# =====================================================

     # QUÉ ES:
     # Bloque reutilizable de código.
     # PARA QUÉ SIRVE:
     # Evitar repetir instrucciones.
     # CUÁNDO USARLO:
     # Cuando realizas una tarea más de una vez.

def saludar():
    print("Hola")

saludar()

# =====================================================

def saludar_persona(nombre):
    print("Hola", nombre)

saludar_persona("Carlos")

# =====================================================

def sumar(a,b):
    return a+b

print(sumar(10,20))

# =====================================================
# class
# =====================================================

     # QUÉ ES:
     # Molde para crear objetos.
     # PARA QUÉ SIRVE:
     # Organizar datos y comportamientos relacionados.
     # CUÁNDO USARLA:
         # Sistemas grandes.
         # Aplicaciones.
         # Machine Learning.
         # Librerías como Pandas.

class Persona:

    def __init__(self,nombre,edad):

        self.nombre = nombre
        self.edad = edad

    def saludar(self):

        print("Hola soy", self.nombre)

persona1 = Persona("Carlos",35)

persona1.saludar()

# =====================================================
# None
# =====================================================

     # PARA QUÉ SIRVE:
     # Representar ausencia de valor.

dato = None

print(dato)

# =====================================================
# pass
# =====================================================

     # PARA QUÉ SIRVE:
     # Reservar espacio para código futuro.

if True:
    pass

# =====================================================
# try / except
# =====================================================

     # QUÉ ES:
     # Manejo de errores.
     # PARA QUÉ SIRVE:
     # Evitar que el programa se detenga.
     # CUÁNDO USARLO:
         # Archivos.
         # Bases de datos.
         # APIs.
         # Entradas de usuario.

try:

    resultado = 10 / 0

except:

    print("Ocurrió un error")

# =====================================================
# IMPORTACIONES
# =====================================================

      # import
      # Cargar módulos completos/librerias.

import math

print(math.sqrt(16))

     # from
     # Importar una función específica.

from math import sqrt

print(sqrt(25))

# =====================================================
# IMPORTACIONES COMUNES PARA ANALISIS DE DATOS
# =====================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =====================================================
# PANDAS BASICO
# =====================================================

     # pd.read_csv()
     # Leer archivos CSV.

# df = pd.read_csv("archivo.csv")

     # pd.read_excel()
     # Leer archivos Excel.

# df = pd.read_excel("archivo.xlsx")

     # df.head()
     # Mostrar primeras filas.

# df.head()

     # df.info()
     # Mostrar estructura y tipos de datos.

# df.info()

     # df.describe()
     # Mostrar estadísticas descriptivas.

# df.describe()

     # df.columns
     # Mostrar nombres de columnas.

# df.columns

     # df.shape
     # Mostrar filas y columnas.

# df.shape

     # df.sort_values()
     # Ordenar registros.

# df.sort_values("ventas")

     # df.groupby()
     # Agrupar información.

# df.groupby("pais").sum()

     # df.dropna()
     # Eliminar nulos.

# df.dropna()

     # df.fillna()
     # Rellenar nulos.

# df.fillna(0)

# =====================================================
# JSON
# =====================================================

     # QUÉ ES:
     # Formato estándar para intercambiar datos.
     # PARA QUÉ SIRVE:
     # Compartir información entre sistemas(APIs).
     # DÓNDE SE UTILIZA:
         # APIs
         # Aplicaciones web
         # Inteligencia Artificial
         # Servicios en la nube
         # Power BI
         # Microsoft 365

# EJEMPLO:

{
    "nombre": "Carlos",
    "edad": 35,
    "activo": True
}

# SE PARECE A:
# Un diccionario de Python.
# IMPORTANCIA:
# La mayoría de APIs modernas devuelven JSON.
