"""
Exercise 13.3 - Analyze @log decorator
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 13.3: Analyzing @log Decorator")
    print("=" * 50)
    
    def log(func):
        def wrapper(*args, **kwargs):
            print(f"\n📝 Llamando función: {func.__name__}")
            print(f"   Argumentos: {args}")
            result = func(*args, **kwargs)
            print(f"   Resultado: {result}")
            return result
        return wrapper
    
    @log
    def suma(a, b):
        return a + b
    
    @log
    def multiplicar(a, b):
        return a * b
    
    print("\n📌 Analysis of @log decorator:")
    print("   - It prints 'Llamando función...' before execution")
    print("   - Shows the arguments passed")
    print("   - Shows the result after execution")
    
    print("\n📌 Testing @log decorator:")
    print("\nCalling suma(2, 3):")
    resultado = suma(2, 3)
    
    print("\nCalling multiplicar(4, 5):")
    resultado = multiplicar(4, 5)
    
    print("\n💡 The @log decorator adds logging without modifying the original functions")