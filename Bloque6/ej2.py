"""
Exercise 6.2 - Iterate through a list of fruits with enumerate()
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 6.2: Enumerate Fruits")
    print("=" * 50)
    
    fruits = ["Apple", "Banana", "Cherry", "Orange", "Mango"]
    
    print("\nFruit list with index:")
    print("-" * 30)
    
    for index, fruit in enumerate(fruits):
        print(f"  Index {index}: {fruit}")