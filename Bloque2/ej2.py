"""
Exercise 2.2 - Create list with 5 elements, access indices and slicing
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 2.2: List Indexing and Slicing")
    print("=" * 50)
    
    my_list = [10, 20, 30, 40, 50]
    
    print(f"\nOriginal list: {my_list}")
    
    print("\n📌 INDEX ACCESS:")
    print(f"  First element (index 0): {my_list[0]}")
    print(f"  Last element (index -1): {my_list[-1]}")
    
    print("\n📌 SLICING [1:4]:")
    print(f"  Elements from index 1 to 3: {my_list[1:4]}")
    
    print("\n📌 MORE SLICING:")
    print(f"  [:3] → {my_list[:3]}")
    print(f"  [2:] → {my_list[2:]}")
    print(f"  [::-1] → {my_list[::-1]}")