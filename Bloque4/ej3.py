"""
Exercise 4.3 - Concatenate number + '5' without casting (shows string concatenation)
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 4.3: String Concatenation without Casting")
    print("=" * 50)
    
    number = input("\nEnter a number: ")
    
    result = number + "5"
    
    print(f"\n📌 Input: '{number}' (type: {type(number).__name__})")
    print(f"📌 Operation: '{number}' + '5' = '{result}'")
    print(f"📌 Result: {result} (type: {type(result).__name__})")
    
    print("\n💡 EXPLANATION:")
    print("  Since input() always returns a string, the + operator")
    print("  concatenates strings instead of adding numbers.")