"""
Exercise 16.3 - Save list of users in JSON and iterate
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 16.3: List of Users in JSON")
    print("=" * 50)
    
    import json
    import os
    
    filename = "users.json"
    users = [
        {"name": "Melannie", "age": 22, "city": "Milagro"},
        {"name": "Carlos", "age": 25, "city": "Guayaquil"}
    ]
    
    print(f"\n📌 Saving users to JSON:")
    for user in users:
        print(f"   {user}")
    
    with open(filename, "w") as file:
        json.dump(users, file, indent=2)
    
    print("\n✅ JSON saved successfully!")
    
    print(f"\n📌 Loading and iterating users:")
    with open(filename, "r") as file:
        loaded_users = json.load(file)
    
    print("\nUsers:")
    for user in loaded_users:
        print(f"   Name: {user['name']}, Age: {user['age']}, City: {user['city']}")
    
    # Clean up
    os.remove(filename)
    print("\n✅ Test file cleaned up")