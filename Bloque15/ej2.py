"""
Exercise 15.2 - filter() to get numbers greater than 3
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 15.2: filter() - Greater than 3")
    print("=" * 50)
    
    numbers = [1, 2, 3, 4, 5]
    
    print(f"\nOriginal list: {numbers}")
    
    greater_than_3 = list(filter(lambda x: x > 3, numbers))
    
    print(f"After filter(x > 3): {greater_than_3}")
    
    print("\n📌 How filter() works:")
    print("  filter(function, iterable) keeps elements where function returns True")