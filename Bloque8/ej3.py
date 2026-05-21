"""
Exercise 8.3 - Demonstrate copy vs reference
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 8.3: Reference vs Copy")
    print("=" * 50)
    
    original = [1, 2, 3]
    
    print(f"\nOriginal list: {original}")
    
    reference = original
    copy_list = original.copy()
    
    print("\n🔹 Modifying reference (add 4):")
    reference.append(4)
    print(f"  After reference.append(4):")
    print(f"    original:  {original}  ← CHANGED!")
    print(f"    reference: {reference}")
    print(f"    copy_list: {copy_list}  ← NOT changed")
    
    print("\n💡 KEY CONCEPT:")
    print("  reference points to the SAME object in memory")
    print("  copy() creates a NEW independent object")