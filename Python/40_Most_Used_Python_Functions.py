#--------------------------------------------#
# 40 FUNCIONES MAS UTILIZADAS EN PYTHON
# Función | Para qué sirve | Ejemplo sencillo
#--------------------------------------------#

#1. 
print()
# Para que sirve:
# Muestra información en pantalla.
#Ejemplo:
print("Hola Mundo")

#--------------------------------------------#

#2. 
input()
#Para qué sirve:
#Solicita datos al usuario.
#Ejemplo:
nombre = input("Escribe tu nombre: ")

#--------------------------------------------#

#3. 
len()
#Para qué sirve:
#Cuenta la cantidad de elementos.
#Ejemplo:
len("Python")

#Resultado:
6

#--------------------------------------------#

#4
type()
#Para qué sirve:
#Muestra el tipo de dato.
#type() es una herramienta de diagnóstico.
#Es perfecta para asegurar la integridad de los datos en un analisis de datos.
#Ejemplo:
type(100)

#Resultado:
<class 'int'>

#--------------------------------------------#

#5
int()
#Para qué sirve:
#Convierte un dato a entero.
#Ejemplo:
int("24.6")

#Resultado:
25

#--------------------------------------------#

#6
float()
#Para qué sirve:
#Convierte un dato a decimal.
#Ejemplo:
float("25.5")

#Resultado:
25.5

#--------------------------------------------#

#7. 
str()
#Para qué sirve:
#Convierte un dato a texto.

#Ejemplo:
str(100)

#Resultado:
"100"

#--------------------------------------------#

#8 
bool()
#Para qué sirve:
#Convierte a Verdadero o Falso.

#Ejemplo:
bool(1)

#Resultado:
True

#--------------------------------------------#

#9
list()
#Para qué sirve:
#Convierte datos en lista.

#Ejemplo:
list("ABC")

#Resultado:
['A','B','C']

#--------------------------------------------#

#10 
tuple()
#Para qué sirve:
#Convierte datos en tupla.

#Ejemplo:
tuple([1,2,3])

#Resultado:
(1,2,3)

#--------------------------------------------#

#11 
dict()
#Para qué sirve:
#Crea diccionarios.

#Ejemplo:
dict(nombre="Lira")

#Resultado:
{'nombre':'Lira'}

#--------------------------------------------#

#12 
set()
#Para qué sirve:
#Crea conjuntos sin duplicados.

#Ejemplo:
set([1,1,2,2,3])

#Resultado:
{1,2,3}

#--------------------------------------------#

#13. 
range()
#Para qué sirve:
#Genera secuencias numéricas.

#Ejemplo:
range(5)

#Resultado:
0,1,2,3,4

#--------------------------------------------#

#14. 
sum()
#Para qué sirve:
#Suma elementos numéricos.

#Ejemplo:
sum([10,20,30])

#Resultado:
60

#--------------------------------------------#

#15. 
max()
#Para qué sirve:
#Obtiene el valor máximo.

#Ejemplo:
max([5,8,3])

#Resultado:
8

#--------------------------------------------#

#16 
min()
#Para qué sirve:
#Obtiene el valor mínimo.

#Ejemplo:
min([5,8,3])

#Resultado:
3

#--------------------------------------------#

#17. 
sorted()
#Para qué sirve:
#Ordena elementos.

#Ejemplo:
sorted([4,2,7,1])

#Resultado:
[1,2,4,7]

#--------------------------------------------#

#18. 
abs()
#Para qué sirve:
#Obtiene el valor absoluto.

#Ejemplo:
abs(-25)

#Resultado:
25

#--------------------------------------------#

#19. 
round()
#Para qué sirve:
#Redondea números.

#Ejemplo:
round(3.14159,2)

#Resultado:
3.14

#--------------------------------------------#

#20. 
pow()
#Para qué sirve:
#Calcula potencias.

#Ejemplo:
pow(2,3)

#Resultado:
8

#--------------------------------------------#

#21. 
enumerate()
#Para qué sirve:
#Devuelve índice y valor.

#Ejemplo:
enumerate(["A","B","C"])

#Resultado:
# 0 A
# 1 B
# 2 C

#--------------------------------------------#

#22 
zip()
#Para qué sirve:
#Une listas elemento por elemento.

#Ejemplo:
zip(["Ana"],[25])

#Resultado:
("Ana",25)

#--------------------------------------------#

#23 
reversed()
#Para qué sirve:
#Invierte una secuencia.

#Ejemplo:
reversed([1,2,3])

#Resultado:
3,2,1

#--------------------------------------------#

#24 
any()
#Para qué sirve:
#Verifica si al menos un valor es True.

#Ejemplo:
any([False,True])

#Resultado:
True

#--------------------------------------------#

#25. 
all()
#Para qué sirve:
#Verifica si todos son True.

#Ejemplo:
all([True,True])

#Resultado:
True

#--------------------------------------------#

#26 
open()
#Para qué sirve:
#Abre archivos.

#Ejemplo:
archivo = open("datos.txt")

#--------------------------------------------#

#27 
format()
#Para qué sirve:
#Da formato a textos.

#Ejemplo:
"Hola {}".format("Lira")

#Resultado:
# Hola Lira

#--------------------------------------------#

#28 
chr()
#Para qué sirve:
#Convierte código ASCII a carácter.

#Ejemplo:
chr(65)

#Resultado:
# A

#--------------------------------------------#

#29 
ord()
#Para qué sirve:
#Convierte carácter a código ASCII.

#Ejemplo:
ord("A")

#Resultado:
65

#--------------------------------------------#

#30 
bin()
#Para qué sirve:
#Convierte a binario.

#Ejemplo:
bin(10)

#Resultado:
0b1010

#--------------------------------------------#

#31
hex()
#Para qué sirve:
#Convierte a hexadecimal.

#Ejemplo:
hex(255)

#Resultado:
0xff

#--------------------------------------------#

#32 
oct()
#Para qué sirve:
#Convierte a octal.

#Ejemplo:
oct(8)

#Resultado:
0o10

#--------------------------------------------#

#33. 
map()
#Para qué sirve:
#Aplica una función a cada elemento.

#Ejemplo:
list(map(int,["1","2","3"]))

#Resultado:
[1,2,3]

#--------------------------------------------#

#34. 
filter()
#Para qué sirve:
#Filtra elementos.

#Ejemplo:
list(filter(lambda x:x>5,[2,6,8]))

#Resultado:
[6,8]

#--------------------------------------------#

#35. 
isinstance()
#Para qué sirve:
#Comprueba el tipo de dato.

#Ejemplo:
isinstance(100,int)

#Resultado:
True

#--------------------------------------------#

#36 
id()
#Para qué sirve:
#Muestra el identificador de un objeto.

#Ejemplo:
id("Python")

#--------------------------------------------#

#37 
help()
#Para qué sirve:
#Muestra ayuda sobre una función.

#Ejemplo:
help(print)

#--------------------------------------------#

#38. 
dir()
#Para qué sirve:
#Muestra métodos disponibles.

#Ejemplo:
dir(str)

#--------------------------------------------#

#39
eval()
#Para qué sirve:
#Ejecuta una expresión como código.

#Ejemplo:
eval("3+2")

#Resultado:
5

#--------------------------------------------#

#40 
sorted()
#Para qué sirve:
#Ordena listas y otros iterables.

#Ejemplo:
sorted(["z","a","b"])

#Resultado:
['a','b','z']
