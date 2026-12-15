import json
import random

archivo_puntajes = "puntajes.txt"


def cargar_preguntas(ruta="preguntas.json"):
    with open(ruta, "r", encoding="utf-8") as archivo:
        diccionario_preguntas = json.load(archivo)
    return diccionario_preguntas


preguntas = cargar_preguntas()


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


def guardar_puntaje(modo, puntaje):
    """Pide el nombre del jugador y guarda 'nombre;modo;puntaje' en archivo_puntajes."""
    nombre = input("\nEscribe tu nombre para guardar tu puntaje: ").strip()
    if not nombre:
        nombre = "Anónimo"
    nombre = nombre.replace(";", ",")

    with open(archivo_puntajes, "a", encoding="utf-8") as archivo:
        archivo.write(f"{nombre};{modo};{puntaje}\n")
    print("Puntaje guardado.")


# ---------------------------------------------------------------------------
# Modo: Quién quiere ser millonario universitario
# ---------------------------------------------------------------------------

def elegir_categoria(datos_preguntas):
    categorias = list(datos_preguntas.keys())

    print("\nCategorías disponibles:\n")
    for i, categoria in enumerate(categorias, start=1):
        print(f"{i}. {categoria}")

    while True:
        entrada = input("\nElige una categoría (número): ").strip()
        if entrada.isdigit() and 1 <= int(entrada) <= len(categorias):
            return categorias[int(entrada) - 1]
        print(f"Opción inválida. Escribe un número entre 1 y {len(categorias)}.")


def niveles_con_preguntas(datos_preguntas, categoria):
    """Devuelve [(puntos, lista_de_preguntas), ...] ordenado de menor a mayor,
    sin los niveles que no tienen preguntas."""
    niveles = []
    for puntos, lista in datos_preguntas[categoria].items():
        if lista:
            niveles.append((int(puntos), lista))
    niveles.sort(key=lambda nivel: nivel[0])
    return niveles


# Si el jugador falla, conserva este porcentaje de lo acumulado (0 = lo pierde todo).
PORCENTAJE_AL_FALLAR = 50


def preguntar_millonario(item, puntos, comodin):
    """Hace una pregunta del modo millonario.

    Además de A, B, C o D, el jugador puede escribir:
      R  -> retirarse con lo acumulado
      50 -> usar el comodín 50:50 (solo una vez por partida)

    Devuelve (resultado, comodin) donde resultado es
    "correcta", "incorrecta" o "retiro", y comodin indica si
    todavía queda disponible.
    """
    correcta = item["respuesta"][0].upper()
    opciones = list(item["opciones"])

    print(f"\n[{puntos} puntos] {item['pregunta']}")
    for opcion in opciones:
        print(opcion)

    while True:
        letras = [opcion[0].upper() for opcion in opciones]
        extras = "R = retirarse"
        if comodin:
            extras += ", 50 = comodín 50:50"
        respuesta = input(f"\nTu respuesta ({', '.join(letras)}) [{extras}]: ").strip().upper()

        if respuesta == "R":
            return "retiro", comodin

        if respuesta == "50" and comodin:
            incorrectas = [letra for letra in letras if letra != correcta]
            if len(incorrectas) >= 2:
                eliminadas = random.sample(incorrectas, 2)
                opciones = [o for o in opciones if o[0].upper() not in eliminadas]
                comodin = False
                print("\nComodín 50:50 usado. Quedan estas opciones:")
                for opcion in opciones:
                    print(opcion)
            else:
                print("No se puede usar el comodín en esta pregunta.")
            continue

        if respuesta in letras:
            break
        print("Opción inválida.")

    if respuesta == correcta:
        print("¡Correcto!")
        return "correcta", comodin

    print(f"Incorrecto. La respuesta era: {item['respuesta']}")
    return "incorrecta", comodin


def jugar_niveles(niveles, indice, acumulado, comodin):
    """Juega los niveles de forma RECURSIVA.

    Cada llamada se encarga de UN nivel y, si el jugador acierta,
    se llama a sí misma para el siguiente (indice + 1).
    Devuelve el puntaje final de la partida.
    """
    # Caso base: ya no quedan niveles, el jugador ganó todo
    if indice == len(niveles):
        print("\n¡Completaste todos los niveles!")
        return acumulado

    puntos, lista = niveles[indice]
    item = random.choice(lista)
    resultado, comodin = preguntar_millonario(item, puntos, comodin)

    # Caso base: el jugador se retira y conserva todo
    if resultado == "retiro":
        print(f"\nTe retiraste con {acumulado} puntos.")
        return acumulado

    # Caso base: el jugador falla y conserva solo una parte
    if resultado == "incorrecta":
        conservado = acumulado * PORCENTAJE_AL_FALLAR // 100
        print(f"\nFin del juego. Te quedas con {conservado} puntos.")
        return conservado

    # Caso recursivo: acertó, suma y pasa al siguiente nivel
    acumulado += puntos
    print(f"Llevas {acumulado} puntos.")
    return jugar_niveles(niveles, indice + 1, acumulado, comodin)


def millonario(preguntas):
    print("Quién quiere ser \033[9mmillonario\033[0m universitario?\n\n")
    print("Elige una categoría y sube de nivel con cada acierto.")
    print("Puedes escribir R para retirarte con lo acumulado,")
    print("y usar una vez el comodín 50:50 escribiendo 50.")
    print(f"Si fallas una pregunta, te quedas con el {PORCENTAJE_AL_FALLAR}% de lo acumulado.")

    # El jugador elige categoría; si no tiene preguntas, elige otra
    while True:
        categoria = elegir_categoria(preguntas)
        niveles = niveles_con_preguntas(preguntas, categoria)
        if niveles:
            break
        print("\nEsa categoría todavía no tiene preguntas. Elige otra.")

    print(f"\n--- {categoria} ---")

    acumulado = jugar_niveles(niveles, 0, 0, True)

    print(f"\nPuntaje final: {acumulado}")
    guardar_puntaje("Millonario", acumulado)
    return acumulado


# ---------------------------------------------------------------------------
# Modo: Trivia por categorías
# ---------------------------------------------------------------------------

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

    niveles = ["100", "200", "300", "400", "500"]
    usadas = set() # Respondidas
    puntaje_total = 0
    total_casillas = len(categorias_elegidas) * len(niveles)
    
    while len(usadas) < total_casillas:
        mostrar_matriz(categorias_elegidas, usadas)
        print(f"\nPuntaje actual: {puntaje_total} puntos")
        
        print("\nCategorías:")
        for i, categoria in enumerate(categorias_elegidas, start=1):
            print(f"  {i}. {categoria}")
            
        selec_cat = input("Elige categoría (número, nombre o 'salir' para terminar): ").strip()
        
        if selec_cat.lower() == "salir":
            break
        if selec_cat.isdigit() and 1 <= int(selec_cat) <= len(categorias_elegidas):
            categoria_sel = categorias_elegidas[int(selec_cat) - 1]
        elif selec_cat in categorias_elegidas:
            categoria_sel = selec_cat
        else:
            print("Categoría inválida. Intenta de nuevo.")
            continue
        
        ptj_sel = input("Elige puntaje (100, 200, 300, 400, 500): ").strip()
        if ptj_sel not in niveles:
            print("Puntaje inválido. Intenta de nuevo.")
            continue
        
        if (categoria_sel, ptj_sel) in usadas:
            print("Esa pregunta ya fue respondida. Elige otra.")
            continue
        
        preguntss = preguntas.get(categoria_sel, {}).get(ptj_sel, [])

        item = random.choice(preguntss)
        usadas.add((categoria_sel, ptj_sel))
        puntaje_total += hacer_pregunta(item, int(ptj_sel))
    
    mostrar_matriz(categorias_elegidas, usadas)
    print(f"\nPuntaje final: {puntaje_total} puntos")
    guardar_puntaje("Categorías", puntaje_total)

# ---------------------------------------------------------------------------
# Menú
# ---------------------------------------------------------------------------

def ver_puntajes():
    registros = []
    try:
        with open(archivo_puntajes, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                partes = linea.strip().split(";")
                if len(partes) == 3 and partes[2].isdigit():
                    registros.append((partes[0], partes[1], int(partes[2])))
    except FileNotFoundError:
        pass

    if not registros:
        print("\nAún no hay puntajes guardados. ¡Juega una partida primero!")
        return

    registros.sort(key=lambda registro: registro[2], reverse=True)

    print("\n" + "=" * 45)
    print("          MEJORES PUNTAJES")
    print("=" * 45)
    print(f"{'#':<4}{'Jugador':<18}{'Modo':<14}{'Puntos':>7}")
    for i, (nombre, modo, puntos) in enumerate(registros[:10], start=1):
        print(f"{i:<4}{nombre:<18}{modo:<14}{puntos:>7}")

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