# =====================================
# EJEMPLO DE PROGRAMACION ORIENTADA A OBJETOS

# La Programacion Orientada a Objetos aparece cuando quieres modelar entidades complejas

# ¿Por qué primero definimos la clase y despues creamos el objeto? 
# ¿Por qué no ponemos directamente los valores al principio?
# La respuesta es porque la clase es el molde y el objeto es la nave real.

#                Programacion Orientada a Objetos
#                             ↓
#             Permite crear componentes reutilizables
#                             ↓
#               Esos componentes se pueden guardar
#                             ↓
#             Terminas construyendo tu propia libreria

# CLASE: Es un MOLDE o PLANTILLA para crear objetos
             # La clase define como seran los objetos que se creen a partir de ella
                 # class Perro

# OBJETO: Es una instancia creada a partir de una clase.
                 # firulais = Perro()

# ATRIBUTOS: Son caracteristicas, datos o informacion almacenados dentro de un objeto. Normalmente NO lleva: ()
                 # self.nombre = "Firulais"
                 # self.edad = 5

# METODO: Es una accion/funcion que pertenece a una clase. Normalmente lleva: ()
             # Los metodos realizan acciones o comportamientos.
                 # def ladrar(self):
                 #     print("Guau!")

#        CLASE
#          │
#          └── Producto
#                 │
#                 ├── ATRIBUTOS
#                 │       ├── nombre
#                 │       ├── precio
#                 │       ├── cantidad
#                 │       └── ubicacion
#                 │
#                 └── MÉTODOS
#                        ├── vender()
#                        ├── agregar_stock()
#                        └── mostrar_info()


#          OBJETOS CREADOS A PARTIR DE LA CLASE

#          Producto 1 → Mouse Logitech
#          Producto 2 → Laptop Dell
#          Producto 3 → Teclado Mecánico



# NAVE ESPACIAL (SPACESHIP)
# =====================================


# Creamos la clase (el molde)
# Una clase es un MOLDE para crear objeto
class Spaceship:

    # Atributo de clase
    # Todas las naves empiezan con el rayo tractor apagado
    tractor_beam = "Apagado"

    # Constructor
    # "def" significa DEFINE FUNCTIO
    # Sirve para crear funciones o metodos
    # __init__ - Constructor
    # Se ejecuta automaticamente al crear una nave
    def __init__(self, name, kind):

        # self significa: "Este objeto actual"(que objeto pertenecen a los datos)
        
        # Crea un atributo llamado "name"
        # Guarda el nombre de la nave
        self.name = name

        # Crea un atributo llamado "kind"
        # Guarda el tipo de nave
        self.kind = kind

        # None: Sin valor
        # La velocidad inicialmente es desconocida
        self.speed = None

    # Este metodo permite activar el motor Warp
    def warp(self, warp):

        # Crea un atributo llamado "warp"
        # Guardamos la velocidad recibida
        self.speed = warp

        # f-string: Permite insertar variables dentro del string(dentro de un texto)
        # Ejemplo:
        # f"Hola {nombre}"
        # Si nombre="Carlos"
        # Resultado:
        # Hola Carlos
        # Mostramos un mensaje
        print(f"Warp {warp}, engage!")

    # Metodo para encender/apagar el rayo tractor
    def tractor(self):

        # if: Indicativo para si se cumple una condicion...
        # == Operador de comparacion de si dos valores son iguales
        # Si esta apagado...
        if self.tractor_beam == "Apagado":

            # Lo encendemos
            self.tractor_beam = "Encendido"

            # Imprimimos: Tractor beem encendido
            print("Tractor beam encendido.")

        # else: Significa "Si NO se cumple el if"
        # Si ya estaba encendido...
        else:

            # Lo apagamos
            self.tractor_beam = "Apagado"

            # Imprimimos: Tractor beem apagado
            print("Tractor beam apagado.")


# =====================================
# CREACION DEL OBJETO
# =====================================

print("Creando nave...\n")

enterprise = Spaceship(
    "Enterprise",
    "Exploracion"
)

# =====================================
# MOSTRAR DATOS INICIALES
# =====================================
# Creamos un objeto.
# Spaceship(...) llama automaticamente al constructor.

# name = Enterprise
# kind = Exploracion

# print: Mostrar en pantalla
# Mostrar en pantalla: Datos iniciales
print("DATOS INICIALES")
# Busca dentro de enterprise y muestra el atributo name 
print("Nombre:", enterprise.name)
# Busca dentro de enterprise y muestra el atributo kind
print("Tipo:", enterprise.kind)
# Busca dentro de enterprise y muestra el atributo speed
print("Velocidad:", enterprise.speed)
# Busca dentro de enterprise y muestra el atributo tractor_beam
print("Tractor:", enterprise.tractor_beam)

# Mostrar en pantalla el resultado ordenado con un espacio de enter("\n")
print("\n--------------------\n")

# =====================================
# ACTIVAR WARP
# =====================================

enterprise.warp(5)

print("Velocidad actual:", enterprise.speed)

# Mostrar en pantalla el resultado ordenado con un espacio de enter("\n")
print("\n--------------------\n")

# =====================================
# ENCENDER RAYO TRACTOR
# =====================================

enterprise.tractor()

print("Estado del tractor:", enterprise.tractor_beam)

# Mostrar en pantalla el resultado ordenado con un espacio de enter("\n")
print("\n--------------------\n")

# =====================================
# APAGAR RAYO TRACTOR
# =====================================

enterprise.tractor()

print("Estado del tractor:", enterprise.tractor_beam)