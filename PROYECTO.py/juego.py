# QUIÉN QUIERE SER MILLONARIO

import random
import time
import os

print("=====================================")
print("     ¿QUIÉN QUIERE SER MILLONARIO?   ")
print("=====================================")

nombre = input("Ingresa tu nombre: ")

print()
print("¡Bienvenido al juego,", nombre, "!")
print("Prepárate para responder las preguntas.")
print("Tienes 10 preguntas para ganar.")
print()

# COMODINES

comodin_50 = True
comodin_amigo = True
comodin_publico = True

# TUPLA CON LAS LETRAS DE LAS RESPUESTAS

letras = ("A", "B", "C", "D")

# PREGUNTAS PRINCIPALES

preguntas = [
    {
        "pregunta": "1. ¿De qué color es el cielo en un día despejado?",
        "opciones": ["A. Verde", "B. Azul", "C. Rojo", "D. Naranja"],
        "respuesta": "B",
        "premio": 100000,
        "pista": "Es del mismo color que el mar profundo o los pitufos."
    },
    {
        "pregunta": "2. ¿Cuántas patas tiene un perro?",
        "opciones": ["A. Dos", "B. Seis", "C. Cuatro", "D. Ocho"],
        "respuesta": "C",
        "premio": 200000,
        "pista": "Tiene el mismo número de ruedas que un coche."
    },
    {
        "pregunta": "3. ¿Cuál es la capital de España?",
        "opciones": ["A. Madrid", "B. Barcelona", "C. Sevilla", "D. Valencia"],
        "respuesta": "A",
        "premio": 300000,
        "pista": "Está justo en el centro del país y allí se encuentra el famoso Museo del Prado."
    },
    {
        "pregunta": "4. ¿Qué planeta es conocido como el planeta rojo?",
        "opciones": ["A. Marte", "B. Venus", "C. Saturno", "D. Júpiter"],
        "respuesta": "A",
        "premio": 400000,
        "pista": "Es nuestro vecino en el sistema solar y se llama igual que el dios romano de la guerra."
    },
    {
        "pregunta": "5. ¿Cuántos continentes hay en la Tierra?",
        "opciones": ["A. 5", "B. 6", "C. 7", "D. 8"],
        "respuesta": "C",
        "premio": 500000,
        "pista": "Es el mismo número de caras que tiene un dado."
    },
    {
        "pregunta": "6. ¿Qué gas es esencial para que podamos respirar?",
        "opciones": ["A. Oxígeno", "B. Nitrógeno", "C. Hidrógeno", "D. Dióxido de carbono"],
        "respuesta": "A",
        "premio": 600000,
        "pista": "Su símbolo en la tabla periódica es la letra O y forma parte de la fórmula del agua (H2O)."
    },
    {
        "pregunta": "7. ¿Cuál es el número primo más bajo?",
        "opciones": ["A. 0", "B. 1", "C. 2", "D. 3"],
        "respuesta": "C",
        "premio": 700000,
        "pista": "Es el único número par en toda la lista de los números primos."
    },
    {
        "pregunta": "8. ¿En qué año llegó el hombre a la Luna?",
        "opciones": ["A. 1965", "B. 1969", "C. 1971", "D. 1973"],
        "respuesta": "B",
        "premio": 800000,
        "pista": "Ocurrió a finales de la década de los 60, cuando Neil Armstrong dio su pequeño paso para el hombre."
    },
    {
        "pregunta": "9. ¿Qué país tiene forma de bota?",
        "opciones": ["A. Grecia", "B. Italia", "C. Turquía", "D. Francia"],
        "respuesta": "B",
        "premio": 900000,
        "pista": "Es el país donde se inventaron la pizza y la pasta."
    },
    {
        "pregunta": "10. ¿Qué elemento químico tiene el símbolo Au?",
        "opciones": ["A. Plata", "B. Aluminio", "C. Oro", "D. Uranio"],
        "respuesta": "C",
        "premio": 1000000,
        "pista": "Es un metal precioso muy brillante y amarillo que se usa para hacer anillos y medallas de primer lugar."
    }
]

# PREGUNTAS DE CAMBIO

preguntasCambio = [
    {
        "pregunta": "¿Quién escribió Cien años de soledad?",
        "opciones": ["A. Mario Vargas Llosa", "B. Gabriel García Márquez", "C. Isabel Allende", "D. Pablo Neruda"],
        "respuesta": "B",
        "pista": "Es el escritor colombiano más famoso de la historia y nació en Aracataca, Magdalena."
    },
    {
        "pregunta": "¿Quién pintó La noche estrellada?",
        "opciones": ["A. Monet", "B. Picasso", "C. Van Gogh", "D. Da Vinci"],
        "respuesta": "C",
        "pista": "Es el famoso pintor pelirrojo que también pintó Los girasoles."
    },
    {
        "pregunta": "¿Cuál es la capital de Nueva Zelanda?",
        "opciones": ["A. Auckland", "B. Wellington", "C. Christchurch", "D. Dunedin"],
        "respuesta": "B",
        "pista": "Es la capital nacional más austral del mundo y se le conoce como la ciudad del viento."
    },
    {
        "pregunta": "¿Cuál es la raíz cuadrada de 144?",
        "opciones": ["A. 10", "B. 11", "C. 12", "D. 14"],
        "respuesta": "C",
        "pista": "Es la cantidad exacta de meses que tiene un año."
    },
    {
        "pregunta": "¿Qué filósofo dijo «Solo sé que no sé nada»?",
        "opciones": ["A. Platón", "B. Sócrates", "C. Aristóteles", "D. Pitágoras"],
        "respuesta": "B",
        "pista": "Fue condenado en Atenas a morir bebiendo un veneno llamado cicuta."
    },
    {
        "pregunta": "¿En qué año comenzó la Primera Guerra Mundial?",
        "opciones": ["A. 1912", "B. 1914", "C. 1916", "D. 1918"],
        "respuesta": "B",
        "pista": "Ocurrió exactamente 100 años antes del Mundial de fútbol de Brasil 2014."
    },
    {
        "pregunta": "¿Qué científico propuso la teoría del electromagnetismo unificado?",
        "opciones": ["A. Isaac Newton", "B. James Clerk Maxwell", "C. Nikola Tesla", "D. Albert Einstein"],
        "respuesta": "B",
        "pista": "Fue un físico escocés del siglo XIX famoso por formular cuatro ecuaciones fundamentales."
    },
    {
        "pregunta": "¿Cuál es el país con más lenguas oficiales reconocidas?",
        "opciones": ["A. Suiza", "B. Sudáfrica", "C. India", "D. Canadá"],
        "respuesta": "B",
        "pista": "Es un país africano que tiene once idiomas oficiales."
    },
    {
        "pregunta": "¿Cuál es el nombre del satélite natural más grande de Saturno?",
        "opciones": ["A. Europa", "B. Titán", "C. Ganimedes", "D. Encélado"],
        "respuesta": "B",
        "pista": "Es la segunda luna más grande de todo el sistema solar."
    },
    {
        "pregunta": "¿Qué obra musical fue compuesta por Stravinski y causó disturbios en su estreno en 1913?",
        "opciones": ["A. El lago de los cisnes", "B. La consagración de la primavera", "C. Carmen", "D. Rapsodia en azul"],
        "respuesta": "B",
        "pista": "Es un ballet famoso cuyo título menciona una ceremonia dedicada a la primavera."
    }
]

# INICIAR EL JUEGO

dinero = 0
indiceCambio = 0

# RECORRER LAS PREGUNTAS UNA POR UNA

for pregunta in preguntas:

    preguntaActual = pregunta
    respuesta = ""

    print()
    print("===================================")
    print(preguntaActual["pregunta"])
    print("===================================")

    # MOSTRAR LAS OPCIONES

    for opcionRespuesta in pregunta["opciones"]:
        print(opcionRespuesta)

    # MENU DE COMODINES

    while respuesta == "":

        print()
        print("COMODINES DISPONIBLES")
        print("1. Comodin 50/50")
        print("2. Llamada a un amigo")
        print("3. Ayuda del publico")
        print("4. Responder pregunta")

        opcion = input("Selecciona una opcion: ")

        # COMODIN 50/50

        if opcion == "1":

            if comodin_50 == True:

                print()
                print("COMODIN 50/50")

                incorrectas = []

                for letra in letras:
                    if letra != pregunta["respuesta"]:
                        incorrectas.append(letra)

                eliminada1 = incorrectas[0]
                eliminada2 = incorrectas[1]

                print("Respuestas disponibles:")

                for opcionRespuesta in pregunta["opciones"]:
                    if opcionRespuesta[0] != eliminada1 and opcionRespuesta[0] != eliminada2:
                        print(opcionRespuesta)

                comodin_50 = False

            else:
                print("Ya utilizaste este comodin.")

        # LLAMADA A UN AMIGO

        elif opcion == "2":

            if comodin_amigo == True:

                print()
                print("LLAMANDO A UN AMIGO...")
                print("Tu amigo dice:")
                print(pregunta["pista"])

                comodin_amigo = False

            else:
                print("Ya utilizaste este comodin.")

        # AYUDA DEL PUBLICO

        elif opcion == "3":

            if comodin_publico == True:

                print()
                print("AYUDA DEL PUBLICO...")
                print("El publico dice:")
                print(pregunta["pista"])

                comodin_publico = False

            else:
                print("Ya utilizaste este comodin.")

        # RESPONDER PREGUNTA

        elif opcion == "4":

            respuesta = input("Selecciona tu respuesta (A, B, C o D): ")
            respuesta = respuesta.upper()

            while respuesta not in letras:
                print("Respuesta no valida. Por favor, intenta de nuevo.")
                respuesta = input("Selecciona tu respuesta (A, B, C o D): ")
                respuesta = respuesta.upper()

        else:
            print("Opcion no valida.")

    # COMPROBAR RESPUESTA

    if respuesta == pregunta["respuesta"]:

        print()
        print("¡Respuesta correcta!")

        dinero = preguntaActual["premio"]
        print("Has ganado:", dinero)
        print("¡Vamos con la siguiente pregunta!")

    else:

        print()
        print("Respuesta incorrecta.")
        print("La respuesta correcta era:", pregunta["respuesta"])

        # PREGUNTA DE CAMBIO

        if indiceCambio < len(preguntasCambio):

            print()
            print("===================================")
            print("PREGUNTA DE CAMBIO")
            print("===================================")

            cambio = preguntasCambio[indiceCambio]

            print(cambio["pregunta"])

            for opcionCambio in cambio["opciones"]:
                print(opcionCambio)

            respuestaCambio = input("Selecciona tu respuesta (A, B, C o D): ")
            respuestaCambio = respuestaCambio.upper()

            while respuestaCambio not in letras:
                print("Respuesta no valida. Por favor, intenta de nuevo.")
                respuestaCambio = input("Selecciona tu respuesta (A, B, C o D): ")
                respuestaCambio = respuestaCambio.upper()

            if respuestaCambio == cambio["respuesta"]:
                print("¡Respuesta correcta!")
            else:
                print("Respuesta incorrecta.")
                print("La respuesta correcta era:", cambio["respuesta"])

            indiceCambio = indiceCambio + 1

        # TERMINAR EL JUEGO SI FALLA

        break


# FINAL DEL JUEGO

print()
print("===================================")
print("FIN DEL JUEGO")
print("Jugador:", nombre)
print("Dinero ganado:", dinero)
print("===================================")
