"""
Exercise 16.1 - Write and read 'Python' in a file
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 16.1: File Write and Read")
    print("=" * 50)
    
    filename = "test.txt"
    
    print(f"\n📌 Writing to file '{filename}'...")
    with open(filename, "w") as file:
        file.write("Python\n")
    
    print("✅ File written successfully!")
    
    print(f"\n📌 Reading from file '{filename}'...")
    with open(filename, "r") as file:
        content = file.read()
    
    print(f"File content: '{content}'")
    
    # Clean up
    import os
    os.remove(filename)
    print("\n✅ Test file cleaned up")