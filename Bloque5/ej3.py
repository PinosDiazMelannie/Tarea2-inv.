"""
Exercise 5.3 - Login system: admin/123
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 5.3: Login System")
    print("=" * 50)
    
    username = input("\nEnter username: ")
    password = input("Enter password: ")
    
    if username == "admin" and password == "123":
        print("\n✅ Welcome! Access granted.")
    else:
        print("\n❌ Access denied. Invalid credentials.")