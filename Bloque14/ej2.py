"""
Exercise 14.2 - Use *list to pass arguments to multiply(a,b,c)
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 14.2: Using *list to Pass Arguments")
    print("=" * 50)
    
    def multiply(a, b, c):
        return a * b * c
    
    numbers = [2, 3, 4]
    
    print(f"\nFunction: multiply(a, b, c) = a * b * c")
    print(f"List: {numbers}")
    
    result = multiply(*numbers)
    
    print(f"\n📌 Using *numbers: multiply(*{numbers})")
    print(f"   Result: {result}")
    
    print("\n💡 * unpacks the list into individual arguments")
    print("   multiply(*[2,3,4]) → multiply(2,3,4)")