"""
Exercise 1.1 - Create Product class with code, name, price
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 1.1: Product Class")
    print("=" * 50)
    
    class Product:
        def __init__(self, code: str, name: str, price: float):
            self.code = code
            self.name = name
            self.price = price
        
        def __str__(self) -> str:
            return f"Product(code='{self.code}', name='{self.name}', price=${self.price:.2f})"
    
    product1 = Product("P001", "Laptop", 900.00)
    product2 = Product("P002", "Mouse", 25.00)
    
    print(f"\nProduct 1: {product1}")
    print(f"Product 2: {product2}")