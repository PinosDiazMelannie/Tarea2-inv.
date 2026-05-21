"""
Exercise 14.1 - Unpacking (10,20,30,40) with *mitad
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 14.1: Unpacking with *middle")
    print("=" * 50)
    
    values = (10, 20, 30, 40)
    
    print(f"\nOriginal tuple: {values}")
    
    first, *middle, last = values
    
    print(f"\n📌 After unpacking:")
    print(f"  first  = {first}")
    print(f"  middle = {middle}")
    print(f"  last   = {last}")
    
    print("\n💡 The * operator captures all middle elements as a list")