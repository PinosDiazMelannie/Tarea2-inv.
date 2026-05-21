"""
Exercise 7.3 - Recursive function to calculate factorial
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 7.3: Recursive Factorial")
    print("=" * 50)
    
    def factorial(n: int) -> int:
        if n < 0:
            raise ValueError("Factorial not defined for negative numbers")
        if n == 0 or n == 1:
            return 1
        return n * factorial(n - 1)
    
    while True:
        try:
            num = int(input("\nEnter a non-negative integer: "))
            if num < 0:
                print("Please enter a non-negative number.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    result = factorial(num)
    print(f"\n{num}! = {result}")