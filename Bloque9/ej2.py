"""
Exercise 9.2 - Unpacking with a, b, *rest
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 9.2: Unpacking with *rest")
    print("=" * 50)
    
    values = (100, 200, 300, 400)
    
    print(f"\nOriginal tuple: {values}")
    
    a, b, *rest = values
    
    print(f"\n📌 After unpacking:")
    print(f"  a = {a}")
    print(f"  b = {b}")
    print(f"  rest = {rest}")
    
    print("\n💡 The *rest captures all remaining elements as a list")