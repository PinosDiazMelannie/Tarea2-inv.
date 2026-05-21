"""
Exercise 10.3 - Demonstrate shallow copy vs copy()
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 10.3: Dictionary Copy vs Reference")
    print("=" * 50)
    
    datos = {"a": 1, "b": 2, "c": 3}
    
    print(f"\nOriginal dictionary: {datos}")
    
    reference = datos
    copy_dict = datos.copy()
    
    print("\n🔹 Modifying reference:")
    reference["b"] = 99
    reference["d"] = 4
    
    print(f"  After modification:")
    print(f"    original:  {datos}  ← CHANGED!")
    print(f"    reference: {reference}")
    print(f"    copy_dict: {copy_dict}  ← NOT changed")
    
    print("\n💡 To avoid modifying the original, use .copy()")