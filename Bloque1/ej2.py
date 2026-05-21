"""
Exercise 1.2 - Add validation for negative price
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 1.2: Product with Price Validation")
    print("=" * 50)
    
    class Product:
        def __init__(self, code: str, name: str, price: float):
            if price < 0:
                raise ValueError(f"Price cannot be negative. Got: {price}")
            self.code = code
            self.name = name
            self.price = price
        
        def __str__(self) -> str:
            return f"Product(code='{self.code}', name='{self.name}', price=${self.price:.2f})"
    
    print("\n✅ Testing valid product (price = 900):")
    try:
        product1 = Product("P001", "Laptop", 900)
        print(f"  Created: {product1}")
    except ValueError as e:
        print(f"  Error: {e}")
    
    print("\n❌ Testing invalid product (price = -10):")
    try:
        product2 = Product("P002", "Mouse", -10)
        print(f"  Created: {product2}")
    except ValueError as e:
        print(f"  Error: {e}")