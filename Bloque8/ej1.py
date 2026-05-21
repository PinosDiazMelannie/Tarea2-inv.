"""
Exercise 8.1 - List with append, sort, display
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 8.1: List Operations")
    print("=" * 50)
    
    my_list = []
    
    print("\n📌 Adding elements with append():")
    my_list.append(5)
    print(f"  append(5) → {my_list}")
    my_list.append(2)
    print(f"  append(2) → {my_list}")
    my_list.append(8)
    print(f"  append(8) → {my_list}")
    my_list.append(1)
    print(f"  append(1) → {my_list}")
    
    print("\n📌 Sorting the list:")
    my_list.sort()
    print(f"  sort() → {my_list}")
    
    print("\n📌 Final sorted list:", my_list)