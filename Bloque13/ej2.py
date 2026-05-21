"""
Exercise 13.2 - Decorator that verifies argument is positive before calculating square
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 13.2: Decorator - Positive Number Validation")
    print("=" * 50)
    
    def positive_only(func):
        def wrapper(x):
            if x < 0:
                print(f"❌ Error: {x} is not positive!")
                return None
            return func(x)
        return wrapper
    
    @positive_only
    def square(x):
        return x ** 2
    
    test_numbers = [5, -3, 10, -7, 2]
    
    print("\n📌 Testing square() with positive validation:")
    print("-" * 40)
    
    for num in test_numbers:
        result = square(num)
        if result is not None:
            print(f"  square({num}) = {result}")