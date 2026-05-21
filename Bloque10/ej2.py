"""
Exercise 10.2 - Iterate over dictionary items
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 10.2: Iterate over Dictionary")
    print("=" * 50)
    
    person = {
        "name": "Melannie",
        "age": 22,
        "city": "UNEMI",
        "career": "Systems Engineering"
    }
    
    print(f"\nDictionary: {person}")
    
    print("\n📌 Iterating over keys and values:")
    print("-" * 35)
    
    for key, value in person.items():
        print(f"  {key} → {value}")
    
    print("\n📌 Alternative - just keys:")
    for key in person.keys():
        print(f"  Key: {key}")
    
    print("\n📌 Alternative - just values:")
    for value in person.values():
        print(f"  Value: {value}")