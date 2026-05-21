"""
Exercise 12.3 - Write try/except that handles both ValueError and ZeroDivisionError
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 12.3: Multiple Exceptions")
    print("=" * 50)
    
    print("\n📌 This program divides two numbers and handles:")
    print("   - ValueError: if input is not a number")
    print("   - ZeroDivisionError: if denominator is zero")
    
    def get_number(prompt: str) -> float:
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("   ❌ That's not a valid number. Try again.")
    
    print("\n" + "-" * 40)
    
    numerator = get_number("Enter numerator: ")
    denominator = get_number("Enter denominator: ")
    
    print("\n📌 Attempting division...")
    
    try:
        result = numerator / denominator
        print(f"✅ Result: {numerator} ÷ {denominator} = {result}")
    except ZeroDivisionError:
        print("❌ ZeroDivisionError: Cannot divide by zero!")
    except ValueError:
        print("❌ ValueError: Invalid number format")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")