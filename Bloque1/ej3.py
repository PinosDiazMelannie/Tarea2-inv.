"""
Exercise 1.3 - Student with notes (empty list by default)
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 1.3: Student Class with Notes")
    print("=" * 50)
    
    class Student:
        def __init__(self, name: str, notes: list = None):
            self.name = name
            if notes is None:
                self.notes = []
            else:
                self.notes = notes
        
        def add_note(self, note: float) -> None:
            if note < 0 or note > 10:
                raise ValueError("Note must be between 0 and 10")
            self.notes.append(note)
        
        def get_average(self) -> float:
            if not self.notes:
                return 0.0
            return sum(self.notes) / len(self.notes)
        
        def __str__(self) -> str:
            return f"Student(name='{self.name}', notes={self.notes}, avg={self.get_average():.2f})"
    
    student1 = Student("Melanie")
    student2 = Student("Carlos", [8, 9, 7])
    
    print(f"\nStudent 1: {student1}")
    print(f"Student 2: {student2}")
    
    print("\nAdding notes to Melanie...")
    student1.add_note(9.5)
    student1.add_note(8.0)
    student1.add_note(9.0)
    
    print(f"After adding: {student1}")