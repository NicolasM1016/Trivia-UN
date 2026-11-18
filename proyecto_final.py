import json
import os

archivo_preguntas = "preguntas.json"
archivo_puntajes = "puntajes.txt"

lista_preguntas = [
    {
        "pregunta": "¿En qué sede principal de la universidad queda la emblemática 'Chec'?",
        "opciones": [
            "A. Sede Medellín", 
            "B. Sede Manizales", 
            "C. Sede Bogotá (Ciudad Universitaria)", 
            "D. Sede Palmira"
        ],
        "respuesta": "C"
    },
    {
        "pregunta": "¿Qué lenguaje de programación estamos usando para este proyecto?",
        "opciones": [
            "A. C++", 
            "B. Python", 
            "C. Java", 
            "D. Assembly"
        ],
        "respuesta": "B"
    }
]

def millonario(preguntas):
    print("Quién quiere ser ̶\033[9mmillonario\033[0m universitario?\n\n")
    puntaje_acumulado = 0
    
    for i, item in enumerate(preguntas):
        print(f"\n[Nivel {i + 1}] {item['pregunta']}")
    
def trivia_categorias():
    print("Trivia de categorías")
    print("Ahí va")
    
def ver_puntajes():
    print("Ver puntajes")
    print("Ahí va")

def mostrar_menu():
    print("\n________________________\n")
    print("       TRIVIA UN        ")
    print("________________________\n")
    print("1. Quién quiere ser ̶\033[9mmillonario\033[0m universitario?")
    print("2. ")
    print("3. Ver puntajes")
    print("4. Salir")

def leer_opcion():
    while True:
        mostrar_menu()
        
        opcion = input("Ingrese una opción (1-4): ")
        
        if opcion == "1":
            millonario(lista_preguntas)
        elif opcion == "2":
            trivia_categorias()
        elif opcion == "3":
            ver_puntajes()
        elif opcion == "4":
            print("Gracias por jugar :D")
            break
        else:
            print("Opción inválida. Por favor, ingrese un número del 1 al 4.")
            
mostrar_menu()
leer_opcion()