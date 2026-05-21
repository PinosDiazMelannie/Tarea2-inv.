"""
Exercise 17.2 - ValidacionMixin with email and age validation
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 17.2: ValidacionMixin")
    print("=" * 50)
    
    class ValidacionMixin:
        def validar_email(self, email: str) -> bool:
            if "@" not in email:
                print(f"   ❌ Invalid email: '{email}' - missing '@'")
                return False
            if ".com" not in email and ".es" not in email and ".org" not in email:
                print(f"   ❌ Invalid email: '{email}' - missing domain (.com, .es, .org)")
                return False
            print(f"   ✅ Valid email: '{email}'")
            return True
        
        def validar_edad(self, edad: int) -> bool:
            if edad < 18:
                print(f"   ❌ Invalid age: {edad} - must be 18 or older")
                return False
            print(f"   ✅ Valid age: {edad}")
            return True
    
    class Usuario(ValidacionMixin):
        def __init__(self, nombre: str, email: str, edad: int):
            self.nombre = nombre
            self.email = email
            self.edad = edad
        
        def registrar(self):
            print(f"\n📌 Registering user: {self.nombre}")
            email_valid = self.validar_email(self.email)
            edad_valid = self.validar_edad(self.edad)
            
            if email_valid and edad_valid:
                print(f"   ✅ User {self.nombre} registered successfully!")
                return True
            else:
                print(f"   ❌ User {self.nombre} registration failed!")
                return False
    
    print("\n📌 Testing ValidacionMixin:")
    
    user1 = Usuario("Melannie", "melanie@unemi.edu.ec", 22)
    user1.registrar()
    
    user2 = Usuario("Carlos", "carlos.email.com", 17)
    user2.registrar()
    
    user3 = Usuario("Ana", "ana@gmail.com", 25)
    user3.registrar()