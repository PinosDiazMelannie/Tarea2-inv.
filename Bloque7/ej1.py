"""
Exercise 7.1 - Function that doubles a number
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 7.1: Double a Number")
    print("=" * 50)
    
    def double(x: float) -> float:
        return x * 2
    
    while True:
        try:
            num = float(input("\nEnter a number: "))
            break
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    print(f"\nDouble of {num} is {double(num)}")