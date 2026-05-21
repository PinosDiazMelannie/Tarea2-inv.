"""
Exercise 11.1 - Union, intersection, difference of sets
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 11.1: Set Operations")
    print("=" * 50)
    
    A = {1, 2, 3, 4}
    B = {3, 4, 5, 6}
    
    print(f"\nSet A: {A}")
    print(f"Set B: {B}")
    
    print("\n📌 Set Operations:")
    print("-" * 30)
    print(f"  Union (A | B):     {A | B}")
    print(f"  Intersection (A & B): {A & B}")
    print(f"  Difference (A - B):  {A - B}")
    print(f"  Difference (B - A):  {B - A}")
    
    print("\n💡 Methods also work:")
    print(f"  A.union(B) = {A.union(B)}")
    print(f"  A.intersection(B) = {A.intersection(B)}")
    print(f"  A.difference(B) = {A.difference(B)}")