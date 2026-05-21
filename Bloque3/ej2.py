"""
Exercise 3.2 - Demonstrate == vs is with identical lists
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 3.2: == vs is Comparison")
    print("=" * 50)
    
    a = [1, 2]
    b = [1, 2]
    c = a
    
    print(f"\na = {a}")
    print(f"b = {b}")
    print(f"c = a (c points to same object as a)")
    
    print("\n" + "-" * 40)
    print("COMPARISONS:")
    print(f"a == b → {a == b}  (True because values are equal)")
    print(f"a is b → {a is b}  (False because different objects in memory)")
    print(f"a is c → {a is c}  (True because same reference)")
    
    print("\n💡 KEY CONCEPT:")
    print("  == compares VALUE (content)")
    print("  is compares REFERENCE (memory address)")