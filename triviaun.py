import json
import random

archivo_puntajes = "puntajes.txt"


def cargar_preguntas(ruta="preguntas.json"):
    with open(ruta, "r", encoding="utf-8") as archivo:
        diccionario_preguntas = json.load(archivo)
    return diccionario_preguntas


preguntas = cargar_preguntas()


def millonario(preguntas):
    print("Quién quiere ser \033[9mmillonario\033[0m universitario?\n\n")
    # TODO: implementar este modo según la estructura del JSON
    # (categoría -> puntaje -> lista de preguntas).
    print("Este modo todavía está en construcción.")


def hacer_pregunta(item, puntos):
    print(f"\n[{puntos} puntos] {item['pregunta']}")
    for opcion in item["opciones"]:
        print(opcion)

    while True:
        respuesta = input("\nTu respuesta (A, B, C o D): ").strip().upper()
        if respuesta in ("A", "B", "C", "D"):
            break
        print("Opción inválida. Escribe A, B, C o D.")

    # item["respuesta"] es algo como "A. Avatar"; comparamos solo la letra
    if respuesta == item["respuesta"][0].upper():
        print("¡Correcto!")
        return puntos

    print(f"Incorrecto. La respuesta era: {item['respuesta']}")
    return 0


def seleccionar_categorias(datos_preguntas):
    categorias_disponibles = list(datos_preguntas.keys())

    print("\n¿Cómo quieres hacer la selección de categorías?\n")
    print("1. Tú seleccionas las categorías")
    print("2. Selección aleatoria de categorías")

    while True:
        modo_seleccion = input("\nElige una opción (1 o 2): ")
        if modo_seleccion in ("1", "2"):
            break
        print("\nOpción inválida. Por favor, ingresa 1 o 2.")

    if modo_seleccion == "2":
        seleccionadas = random.sample(categorias_disponibles, k=5)
        print(f"\nCategorías elegidas al azar: {', '.join(seleccionadas)}")
        return seleccionadas

    print("\nCategorias disponibles:\n")
    for i, categoria in enumerate(categorias_disponibles, start=1):
        print(f"{i}. {categoria}")
            
    print("\nEscribe los números de 5 categorías que deseas seleccionar, separados por comas (por ejemplo: 1,3,5):")
    
    entrada = input("\nTu selección: ").strip()
    
    if len(entrada.split(',')) > 5:
        print("\nHas ingresado más de 5 categorías. Se seleccionarán solo las primeras 5.")
        entrada = ",".join(entrada.split(",")[:5])

    seleccionadas = []    
    for num in entrada.split(","):
        indice = int(num) - 1
        category = categorias_disponibles[indice]
        if category not in seleccionadas:
            seleccionadas.append(category)

    print(f"\nCategorías seleccionadas: {', '.join(seleccionadas)}")
    return seleccionadas

def mostrar_matriz(categorias, usadas):
    niveles = ["100", "200", "300", "400", "500"]
    print()

    # Fila de encabezado con los nombres de las categorías
    for categoria in categorias:
        print(f"{categoria:<18}", end="")
    print()

    # Una fila por cada puntaje
    for nivel in niveles:
        for categoria in categorias:
            if (categoria, nivel) in usadas:
                texto = "--"      # pregunta ya respondida
            else:
                texto = nivel
            print(f"{texto:<18}", end="")
        print()

def trivia_categorias():
    print("\n\n" + "_" * 25 + "\n")
    print("  Trivia de categorías")
    print("_" * 25 + "\n")

    print("\nEn este modo, tendrás que responder preguntas de diferentes categorías. Cada pregunta tiene un puntaje diferente, y tu objetivo es acumular la mayor cantidad de puntos posible.")
    categorias_elegidas = seleccionar_categorias(preguntas)

    puntaje_total = 0
    for categoria in categorias_elegidas:
        print(f"\n--- {categoria} ---")
        for puntos, lista in preguntas[categoria].items():
            if not lista:
                continue  # TODO: llenar el JSON con más preguntas
            item = random.choice(lista)
            puntaje_total += hacer_pregunta(item, int(puntos))

    print(f"\nPuntaje final: {puntaje_total}")
    # TODO: guardar el puntaje en archivo_puntajes
    return puntaje_total


def ver_puntajes():
    # TODO: leer y mostrar los puntajes guardados en archivo_puntajes
    print("Ver puntajes")
    print("Ahí va")


def mostrar_menu():
    print("\n" + "=" * 25 + "\n")
    print("       TRIVIA UN        ")
    print("\n" + "=" * 25 + "\n")
    print("1. Quién quiere ser \033[9mmillonario\033[0m universitario?")
    print("2. Trivia por categorías")
    print("3. Ver puntajes")
    print("4. Salir")


def leer_opcion():
    while True:
        mostrar_menu()

        opcion = input("\nIngrese una opción (1-4): ")

        if opcion == "1":
            millonario(preguntas)
        elif opcion == "2":
            trivia_categorias()
        elif opcion == "3":
            ver_puntajes()
        elif opcion == "4":
            print("Gracias por jugar :D")
            break
        else:
            print("Opción inválida. Por favor, ingrese un número del 1 al 4.")


if __name__ == "__main__":
    leer_opcion()

