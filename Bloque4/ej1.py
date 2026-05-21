"""
Exercise 4.1 - Ask for name and age, show personalized message
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 4.1: Personalized Message")
    print("=" * 50)
    
    # Validación para el nombre: solo letras y espacios
    while True:
        name = input("\nEnter your name: ")
        if name and all(c.isalpha() or c.isspace() for c in name):
            break
        else:
            print("Invalid input. Name must contain only letters and spaces. Try again.")
    
    while True:
        try:
            age = int(input("Enter your age: "))
            if age < 0:
                print("Age cannot be negative. Try again.")
                continue
            if age > 99:
                print("Age cannot have more than 2 digits. Try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    print(f"\n✨ Hello {name}, you are {age} years old!") 