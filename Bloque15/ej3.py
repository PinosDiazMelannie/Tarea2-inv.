"""
Exercise 15.3 - reduce() to multiply all elements
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 15.3: reduce() - Multiply All Elements")
    print("=" * 50)
    
    from functools import reduce
    
    numbers = [1, 2, 3, 4]
    
    print(f"\nOriginal list: {numbers}")
    
    product = reduce(lambda x, y: x * y, numbers)
    
    print(f"After reduce(x × y): {product}")
    
    print("\n📌 How reduce() works:")
    print("  Step 1: 1 × 2 = 2")
    print("  Step 2: 2 × 3 = 6")
    print("  Step 3: 6 × 4 = 24")
    
    print("\n💡 reduce() reduces a list to a single accumulated value")