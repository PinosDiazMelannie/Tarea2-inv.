"""
Exercise 9.1 - Immutable tuple (try to modify)
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 9.1: Immutable Tuple")
    print("=" * 50)
    
    my_tuple = (10, 20, 30, 40)
    
    print(f"\nTuple created: {my_tuple}")
    print(f"Type: {type(my_tuple).__name__}")
    
    print("\n❌ Attempting to modify tuple...")
    print("   Trying: my_tuple[0] = 100")
    
    try:
        my_tuple[0] = 100
    except TypeError as e:
        print(f"\n✅ Error caught: {e}")
        print("   Tuples are IMMUTABLE - they cannot be modified after creation!")
    
    print(f"\nTuple remains unchanged: {my_tuple}")