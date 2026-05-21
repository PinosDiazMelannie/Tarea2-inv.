"""
Exercise 5.1 - Determine if a number is even or odd
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 5.1: Even or Odd")
    print("=" * 50)
    
    while True:
        try:
            number = int(input("\nEnter a number: "))
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    if number % 2 == 0:
        print(f"\n✅ {number} is EVEN")
    else:
        print(f"\n✅ {number} is ODD")