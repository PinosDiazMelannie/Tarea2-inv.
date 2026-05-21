"""
Exercise 13.1 - Decorator that prints 'Iniciando...' before executing function
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 13.1: Decorator - Iniciando...")
    print("=" * 50)
    
    def iniciando_decorator(func):
        def wrapper(*args, **kwargs):
            print("\n🚀 Iniciando...")
            result = func(*args, **kwargs)
            print("🏁 Finalizado!")
            return result
        return wrapper
    
    @iniciando_decorator
    def saludar(name: str):
        print(f"   Hola {name}!")
    
    @iniciando_decorator
    def sumar(a, b):
        print(f"   Calculando {a} + {b}...")
        return a + b
    
    print("\n📌 Calling decorated function 'saludar':")
    saludar("Melannie")
    
    print("\n📌 Calling decorated function 'sumar':")
    result = sumar(5, 3)
    print(f"   Resultado: {result}")