"""
Exercise 11.2 - Remove duplicates from list using set
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 11.2: Remove Duplicates with Set")
    print("=" * 50)
    
    my_list = [1, 2, 2, 3, 3, 3, 4]
    
    print(f"\nOriginal list with duplicates: {my_list}")
    
    unique_list = list(set(my_list))
    
    print(f"List after removing duplicates: {unique_list}")
    
    print("\n💡 How it works:")
    print("  1. set(my_list) removes duplicates")
    print("  2. list(...) converts back to list")
    print("  Note: Order may change because sets are unordered")