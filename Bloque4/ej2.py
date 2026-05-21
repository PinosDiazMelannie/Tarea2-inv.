"""
Exercise 4.2 - Read two numbers, calculate sum and average
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 4.2: Sum and Average")
    print("=" * 50)
    
    def get_number(prompt: str) -> float:
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Invalid input. Please enter a number.")
    
    num1 = get_number("\nEnter first number: ")
    num2 = get_number("Enter second number: ")
    
    total = num1 + num2
    average = total / 2
    
    print(f"\n📊 Results:")
    print(f"  Sum = {total}")
    print(f"  Average = {average}")