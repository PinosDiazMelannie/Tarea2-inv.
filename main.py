"""
Main Entry Point - Menu Principal y Submenús para POO Python Guide
Author: Melanie Pinos
UNEMI - 22 años
"""

import importlib
import sys
import os
from utils import (
    Colors, mostrar_menu_principal, mostrar_submenu, pedir_opcion, 
    pausar, clear_screen, mostrar_mensaje_error, print_banner, 
    center, get_terminal_width, print_line, print_centered, mostrar_mensaje_exito
)

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Definición de bloques con sus títulos, ejercicios e iconos
BLOQUES = {
    0: {
        "titulo": "BLOQUE 0: INTRO A POO",
        "icono": "🏠",
        "ejercicios": [
            ("Ejercicio 1 - Clases biblioteca", "Bloque0.ej1"),
            ("Ejercicio 2 - Instancias de Persona", "Bloque0.ej2"),
            ("Ejercicio 3 - Diferencia clase/objeto", "Bloque0.ej3"),
        ]
    },
    1: {
        "titulo": "BLOQUE 1: CONSTRUCTOR __init__",
        "icono": "🏗️",
        "ejercicios": [
            ("Ejercicio 1 - Clase Producto", "Bloque1.ej1"),
            ("Ejercicio 2 - Validación precio negativo", "Bloque1.ej2"),
            ("Ejercicio 3 - Estudiante con notas", "Bloque1.ej3"),
            ("Ejercicio 4 - @classmethod desde diccionario", "Bloque1.ej4"),
        ]
    },
    2: {
        "titulo": "BLOQUE 2: VARIABLES Y TIPOS DE DATOS",
        "icono": "📊",
        "ejercicios": [
            ("Ejercicio 1 - Tipos simples y complejos", "Bloque2.ej1"),
            ("Ejercicio 2 - Lista índices y slicing", "Bloque2.ej2"),
            ("Ejercicio 3 - Clase str/list/dict", "Bloque2.ej3"),
        ]
    },
    3: {
        "titulo": "BLOQUE 3: OPERADORES",
        "icono": "🧮",
        "ejercicios": [
            ("Ejercicio 1 - Operadores aritméticos", "Bloque3.ej1"),
            ("Ejercicio 2 - == vs is", "Bloque3.ej2"),
            ("Ejercicio 3 - Precedencia operadores", "Bloque3.ej3"),
        ]
    },
    4: {
        "titulo": "BLOQUE 4: ENTRADA Y SALIDA",
        "icono": "📝",
        "ejercicios": [
            ("Ejercicio 1 - Nombre y edad", "Bloque4.ej1"),
            ("Ejercicio 2 - Suma y promedio", "Bloque4.ej2"),
            ("Ejercicio 3 - Concatenación sin casting", "Bloque4.ej3"),
        ]
    },
    5: {
        "titulo": "BLOQUE 5: CONDICIONALES",
        "icono": "⚖️",
        "ejercicios": [
            ("Ejercicio 1 - Par o impar", "Bloque5.ej1"),
            ("Ejercicio 2 - Calificación letra", "Bloque5.ej2"),
            ("Ejercicio 3 - Sistema login", "Bloque5.ej3"),
        ]
    },
    6: {
        "titulo": "BLOQUE 6: BUCLES",
        "icono": "🔄",
        "ejercicios": [
            ("Ejercicio 1 - Números 1 al 10 con while", "Bloque6.ej1"),
            ("Ejercicio 2 - Enumerate frutas", "Bloque6.ej2"),
            ("Ejercicio 3 - List comprehension cuadrados", "Bloque6.ej3"),
        ]
    },
    7: {
        "titulo": "BLOQUE 7: FUNCIONES",
        "icono": "⚙️",
        "ejercicios": [
            ("Ejercicio 1 - Doble de un número", "Bloque7.ej1"),
            ("Ejercicio 2 - Suma con *args", "Bloque7.ej2"),
            ("Ejercicio 3 - Factorial recursivo", "Bloque7.ej3"),
        ]
    },
    8: {
        "titulo": "BLOQUE 8: LISTAS",
        "icono": "📋",
        "ejercicios": [
            ("Ejercicio 1 - Append y sort", "Bloque8.ej1"),
            ("Ejercicio 2 - Suma, max, min", "Bloque8.ej2"),
            ("Ejercicio 3 - Copia vs referencia", "Bloque8.ej3"),
        ]
    },
    9: {
        "titulo": "BLOQUE 9: TUPLAS",
        "icono": "🔷",
        "ejercicios": [
            ("Ejercicio 1 - Tupla inmutable", "Bloque9.ej1"),
            ("Ejercicio 2 - Unpacking", "Bloque9.ej2"),
            ("Ejercicio 3 - Recorrer coordenadas", "Bloque9.ej3"),
        ]
    },
    10: {
        "titulo": "BLOQUE 10: DICCIONARIOS",
        "icono": "📖",
        "ejercicios": [
            ("Ejercicio 1 - Dict persona", "Bloque10.ej1"),
            ("Ejercicio 2 - Iterar items", "Bloque10.ej2"),
            ("Ejercicio 3 - Copia vs copy", "Bloque10.ej3"),
        ]
    },
    11: {
        "titulo": "BLOQUE 11: CONJUNTOS",
        "icono": "🔢",
        "ejercicios": [
            ("Ejercicio 1 - Unión, intersección", "Bloque11.ej1"),
            ("Ejercicio 2 - Eliminar duplicados", "Bloque11.ej2"),
            ("Ejercicio 3 - Diferencia simétrica", "Bloque11.ej3"),
        ]
    },
    12: {
        "titulo": "BLOQUE 12: EXCEPCIONES",
        "icono": "⚠️",
        "ejercicios": [
            ("Ejercicio 1 - ValueError", "Bloque12.ej1"),
            ("Ejercicio 2 - IndexError", "Bloque12.ej2"),
            ("Ejercicio 3 - Múltiples excepciones", "Bloque12.ej3"),
        ]
    },
    13: {
        "titulo": "BLOQUE 13: DECORADORES",
        "icono": "🎨",
        "ejercicios": [
            ("Ejercicio 1 - Decorador Iniciando", "Bloque13.ej1"),
            ("Ejercicio 2 - Validación positiva", "Bloque13.ej2"),
            ("Ejercicio 3 - Decorador @log", "Bloque13.ej3"),
        ]
    },
    14: {
        "titulo": "BLOQUE 14: UNPACKING",
        "icono": "📦",
        "ejercicios": [
            ("Ejercicio 1 - Unpacking *mitad", "Bloque14.ej1"),
            ("Ejercicio 2 - *lista argumentos", "Bloque14.ej2"),
            ("Ejercicio 3 - **combinar dicts", "Bloque14.ej3"),
        ]
    },
    15: {
        "titulo": "BLOQUE 15: HIGHER ORDER FUNCTIONS",
        "icono": "📈",
        "ejercicios": [
            ("Ejercicio 1 - map incrementar", "Bloque15.ej1"),
            ("Ejercicio 2 - filter mayores", "Bloque15.ej2"),
            ("Ejercicio 3 - reduce multiplicar", "Bloque15.ej3"),
        ]
    },
    16: {
        "titulo": "BLOQUE 16: ARCHIVOS",
        "icono": "💾",
        "ejercicios": [
            ("Ejercicio 1 - Escribir y leer", "Bloque16.ej1"),
            ("Ejercicio 2 - JSON x:10 y:20", "Bloque16.ej2"),
            ("Ejercicio 3 - Lista usuarios JSON", "Bloque16.ej3"),
        ]
    },
    17: {
        "titulo": "BLOQUE 17: MIXINS",
        "icono": "🔧",
        "ejercicios": [
            ("Ejercicio 1 - PromedioMixin", "Bloque17.ej1"),
            ("Ejercicio 2 - ValidacionMixin", "Bloque17.ej2"),
            ("Ejercicio 3 - ExportarMixin", "Bloque17.ej3"),
        ]
    },
}

def ejecutar_ejercicio(module_name: str):
    """Dynamically import and execute an exercise."""
    try:
        module = importlib.import_module(module_name)
        if hasattr(module, "run"):
            clear_screen()
            print_banner(f" EJECUTANDO {module_name} ")
            module.run()
        else:
            mostrar_mensaje_error(f"{module_name} no tiene función run()")
    except ModuleNotFoundError:
        mostrar_mensaje_error(f"No se encontró el módulo: {module_name}")

def crear_estructura_carpetas():
    """Create folder structure for all blocks if they don't exist."""
    for bloque_id in range(len(BLOQUES)):
        carpeta = f"Bloque{bloque_id}"
        if not os.path.exists(carpeta):
            os.makedirs(carpeta)
            print(f"✓ Carpeta creada: {carpeta}")

def crear_archivos_ejercicios():
    """Create template files for exercises if they don't exist."""
    for bloque_id, info in BLOQUES.items():
        for idx, (desc, module_name) in enumerate(info["ejercicios"], start=1):
            nombre_archivo = f"Bloque{bloque_id}/ej{idx}.py"
            if not os.path.exists(nombre_archivo):
                with open(nombre_archivo, "w", encoding="utf-8") as f:
                    f.write(f'''"""
{desc}
Author: Melanie Pinos
UNEMI - 22 años
Bloque {bloque_id} - Ejercicio {idx}
"""

def run():
    """Main function to execute the exercise."""
    print("\\n" + "=" * 60)
    print(f" EJERCICIO {idx}: {desc}")
    print("=" * 60)
    
    # TODO: Implement the exercise here
    print("\\n📝 Este ejercicio está pendiente de implementación.")
    print("💡 Implementa la lógica según lo solicitado.\\n")

if __name__ == "__main__":
    run()
''')
                print(f"✓ Archivo creado: {nombre_archivo}")

def main():
    """Main program entry point."""
    # Crear estructura de carpetas y archivos si no existen
    crear_estructura_carpetas()
    crear_archivos_ejercicios()
    
    # Crear lista de opciones del menú principal
    opciones_principales = [BLOQUES[i]["titulo"] for i in range(len(BLOQUES))]
    
    while True:
        mostrar_menu_principal(opciones_principales)
        opcion = pedir_opcion()
        
        if opcion == 0:
            clear_screen()
            width = get_terminal_width()
            print_centered("🎉 GRACIAS POR USAR LA GUÍA POO PYTHON! 🎉", Colors.GREEN, True)
            print_centered("Melanie Pinos - UNEMI", Colors.YELLOW, True)
            print_centered("🐍✨", Colors.CYAN, True)
            print()
            break
        
        if 0 <= opcion <= 17:
            bloque = BLOQUES[opcion]
            titulo = bloque["titulo"]
            icono = bloque["icono"]
            ejercicios = bloque["ejercicios"]
            
            while True:
                # Mostrar submenú del bloque
                lista_descripciones = [ej[0] for ej in ejercicios]
                mostrar_submenu(titulo, lista_descripciones, icono)
                sub_opcion = pedir_opcion()
                
                if sub_opcion == 0:
                    break
                
                if 1 <= sub_opcion <= len(ejercicios):
                    _, module_name = ejercicios[sub_opcion - 1]
                    ejecutar_ejercicio(module_name)
                    pausar()
                else:
                    mostrar_mensaje_error("Opción inválida")
                    pausar()
        else:
            mostrar_mensaje_error("Opción inválida")
            pausar()

if __name__ == "__main__":
    main()