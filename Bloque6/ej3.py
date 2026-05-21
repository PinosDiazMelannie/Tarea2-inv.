"""
Exercise 6.3 - List of squares of even numbers from 1 to 10 using list comprehension
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 6.3: Squares of Even Numbers")
    print("=" * 50)
    
    squares = [x**2 for x in range(1, 11) if x % 2 == 0]
    
    print(f"\nEven numbers from 1 to 10: [2, 4, 6, 8, 10]")
    print(f"Squares of even numbers: {squares}")
    
    print("\n📌 List Comprehension used:")
    print("  [x**2 for x in range(1, 11) if x % 2 == 0]")