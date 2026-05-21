"""
Exercise 11.3 - Symmetric difference (A|B) - (A&B)
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 11.3: Symmetric Difference")
    print("=" * 50)
    
    A = {1, 2, 3, 4}
    B = {3, 4, 5, 6}
    
    print(f"\nSet A: {A}")
    print(f"Set B: {B}")
    
    union = A | B
    intersection = A & B
    result = union - intersection
    
    print("\n📌 Calculation:")
    print(f"  A | B (union) = {union}")
    print(f"  A & B (intersection) = {intersection}")
    print(f"  (A|B) - (A&B) = {result}")
    
    print("\n📌 This is called SYMMETRIC DIFFERENCE")
    print(f"  Elements that are in A or B but NOT in both")
    print(f"\n  Python shortcut: A ^ B = {A ^ B}")
    
    print("\n💡 Symmetric difference = elements NOT shared between sets")