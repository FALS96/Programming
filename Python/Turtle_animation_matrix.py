from turtle import *                          # Importa todas las funciones de Turtle
import random                                 # Permite generar números y elecciones aleatorias


setup(width=800, height=600)                  # Crea una ventana de 800x600 píxeles
bgcolor("black")                              # Fondo negro estilo Matrix

tracer(0)                                     # Desactiva el redibujado automático
hideturtle()                                  # Oculta la tortuga principal


chars = "01"                                  # Caracteres que aparecerán en pantalla

num_columns = 80                              # Cantidad de columnas de lluvia digital

font = ("Courier", 14, "bold")                # Tipo, tamaño y estilo de fuente

columns = []                                  # Lista que almacenará la información de cada columna

                                              # Degradado desde blanco brillante hasta verde oscuro
trail_colors = [
    "lime",                                   # Cabeza brillante
    "#32CD28",                              # Verde muy claro
    "#32CD29",                              # Verde claro
    "#32CD30",                              # Verde intermedio claro
    "lime",                                   # Verde neón
    "#32CD32",                              # Verde lima oscuro
    "green",                                  # Verde estándar
    "#228B22",                              # Verde bosque
    "#006400",                              # Verde oscuro
    "#004B00",                              # Verde muy oscuro
    "#003200",                              # Casi negro
    "#001A00"                               # Último nivel del rastro
]

writer = Turtle()                             # Tortuga que dibujará los caracteres
writer.hideturtle()                           # Oculta su ícono
writer.penup()                                # Evita dibujar líneas
writer.speed(0)                               # Máxima velocidad de movimiento


for i in range(num_columns):                  # Repite el proceso por cada columna

    x = -390 + (i * 10)                       # Posición horizontal con separación de 10 px

    columns.append({                          # Guarda configuración de la columna

        "x": x,                               # Coordenada horizontal fija

        "head_y": random.randint(             # Punto inicial de la cabeza
            -300,
            300
        ),

        "speed": random.uniform(              # Velocidad aleatoria
            0.8,
            3.0
        ),

        "length": random.randint(             # Longitud aleatoria del rastro
            12,
            25
        )

    })


def move_rain():

    writer.clear()                            # Borra el frame anterior

    for column in columns:                    # Recorre cada columna

        x = column["x"]                       # Obtiene posición X
        head_y = column["head_y"]             # Obtiene posición actual Y de la cabeza


        for index in range(column["length"]): # Recorre toda la cola de la columna

            y = head_y + (index * 20)         # Calcula posición vertical de cada carácter

            if y > 300:                       # Evita dibujar fuera de la pantalla
                continue

            color = trail_colors[             # Selecciona color del degradado
                min(
                    index,
                    len(trail_colors) - 1
                )
            ]

            writer.goto(                      # Mueve la tortuga escritora
                x,
                y
            )

            writer.pencolor(color)            # Cambia el color del carácter

            writer.write(
                random.choice(chars),         # Elige aleatoriamente un 0 o un 1
                align="center",               # Centra el texto
                font=font                     # Aplica la fuente definida
            )


        column["head_y"] -= (                # Desplaza la columna hacia abajo
            10 * column["speed"]             # Cada columna tiene velocidad propia
        )


        if column["head_y"] < -500:          # Si desaparece por abajo

            column["head_y"] = 350           # Vuelve a aparecer arriba

            column["speed"] = random.uniform(
                0.8,
                3.0
            )                                # Genera nueva velocidad

            column["length"] = random.randint(
                12,
                25
            )                                # Genera nuevo tamaño de cola

    update()                                 # Refresca toda la pantalla

    ontimer(
        move_rain,
        20                                   # Ejecuta de nuevo en 20 ms
    )

move_rain()                                  # Lanza la animación

done()                                       # Mantiene abierta la ventana