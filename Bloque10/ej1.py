"""
Exercise 10.1 - Dict person with [] and get()
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 10.1: Dictionary Access")
    print("=" * 50)
    
    person = {
        "name": "Melannie",
        "age": 22,
        "city": "UNEMI"
    }
    
    print(f"\nDictionary: {person}")
    
    print("\n📌 Access with [] (square brackets):")
    print(f"  person['name'] = {person['name']}")
    print(f"  person['age'] = {person['age']}")
    print(f"  person['city'] = {person['city']}")
    
    print("\n📌 Access with get() (safe access):")
    print(f"  person.get('name') = {person.get('name')}")
    print(f"  person.get('country') = {person.get('country', 'Not found')}")
    
    print("\n💡 get() is safer because it doesn't throw KeyError")