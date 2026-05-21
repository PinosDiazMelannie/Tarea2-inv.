"""
Exercise 9.3 - Iterate through list of coordinates with for
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 9.3: Iterate through Coordinates")
    print("=" * 50)
    
    coordinates = [(1, 2), (3, 4), (5, 6)]
    
    print(f"\nCoordinates: {coordinates}")
    print("\n📌 Iterating with unpacking:")
    print("-" * 30)
    
    for x, y in coordinates:
        print(f"  x = {x}, y = {y}")