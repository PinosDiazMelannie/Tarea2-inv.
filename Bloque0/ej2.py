"""
Exercise 0.2 - Create Person class with name and age
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 0.2: Person Class")
    print("=" * 50)
    
    class Person:
        def __init__(self, name: str, age: int):
            if age < 0:
                raise ValueError("Age cannot be negative")
            self.name = name
            self.age = age
        
        def __str__(self) -> str:
            return f"Person(name='{self.name}', age={self.age})"
    
    person1 = Person("Melanie", 22)
    person2 = Person("Carlos", 25)
    person3 = Person("Ana", 30)
    
    print(f"\nObject 1: {person1}")
    print(f"Object 2: {person2}")
    print(f"Object 3: {person3}")