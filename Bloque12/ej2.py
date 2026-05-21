"""
Exercise 12.2 - Catch IndexError when accessing list[5] in a list of 3 elements
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 12.2: IndexError Exception")
    print("=" * 50)
    
    my_list = [10, 20, 30]
    
    print(f"\nList created: {my_list}")
    print(f"Length of list: {len(my_list)}")
    print(f"Valid indices: 0 to {len(my_list) - 1}")
    
    print("\n📌 Trying to access index 5...")
    
    try:
        element = my_list[5]
        print(f"Element at index 5: {element}")
    except IndexError as e:
        print(f"❌ IndexError caught: {e}")
        print(f"   You tried to access index 5, but the list only has {len(my_list)} elements.")
    
    print("\n✅ Accessing valid indices works fine:")
    print(f"  my_list[0] = {my_list[0]}")
    print(f"  my_list[1] = {my_list[1]}")
    print(f"  my_list[2] = {my_list[2]}")