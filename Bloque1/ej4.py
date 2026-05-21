"""
Exercise 1.4 - Add classmethod from_dictionary
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 1.4: Classmethod from_dictionary")
    print("=" * 50)
    
    class Student:
        def __init__(self, name: str, notes: list = None):
            self.name = name
            if notes is None:
                self.notes = []
            else:
                self.notes = notes
        
        @classmethod
        def from_dictionary(cls, data: dict):
            name = data.get("name")
            notes = data.get("notes", None)
            
            if not name:
                raise ValueError("Dictionary must contain 'name' key")
            
            return cls(name, notes)
        
        def __str__(self) -> str:
            return f"Student(name='{self.name}', notes={self.notes})"
    
    data1 = {"name": "Melanie", "notes": [9, 8, 10]}
    data2 = {"name": "Carlos"}
    
    student1 = Student.from_dictionary(data1)
    student2 = Student.from_dictionary(data2)
    
    print(f"\nStudent from {data1}: {student1}")
    print(f"Student from {data2}: {student2}")