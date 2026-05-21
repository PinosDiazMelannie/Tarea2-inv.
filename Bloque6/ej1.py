"""
Exercise 6.1 - Print numbers 1 to 10 using while
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 6.1: Numbers 1 to 10 with while")
    print("=" * 50)
    
    print("\nNumbers 1 to 10:")
    print("-" * 20)
    
    i = 1
    while i <= 10:
        print(f"  {i}")
        i += 1