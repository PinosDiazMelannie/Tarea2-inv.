"""
Exercise 12.1 - Catch ValueError when converting user input to int
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 12.1: ValueError Exception")
    print("=" * 50)
    
    print("\n📌 This program demonstrates ValueError handling")
    
    while True:
        user_input = input("\nEnter a number: ")
        
        try:
            number = int(user_input)
            print(f"✅ Success! You entered the number: {number}")
            break
        except ValueError as e:
            print(f"❌ ValueError caught: {e}")
            print("   That's not a valid integer. Please try again.")