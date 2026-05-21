"""
Exercise 15.1 - map() to increment each element by 1
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 15.1: map() - Increment by 1")
    print("=" * 50)
    
    numbers = [2, 4, 6]
    
    print(f"\nOriginal list: {numbers}")
    
    incremented = list(map(lambda x: x + 1, numbers))
    
    print(f"After map(x → x+1): {incremented}")
    
    print("\n📌 How map() works:")
    print("  map(function, iterable) applies function to each element")
    print("  lambda x: x + 1 is an anonymous function")