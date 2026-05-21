"""
Exercise 2.3 - Class with method declaring str, list, dict
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 2.3: Class with String, List and Dictionary")
    print("=" * 50)
    
    class DataHandler:
        def __init__(self, text: str, items: list, info: dict):
            self.text = text
            self.items = items
            self.info = info
        
        def display_data(self) -> None:
            print(f"\n  First character of text: '{self.text[0]}'")
            print(f"  Last element of list: {self.items[-1]}")
            print(f"  Value of key 'city': {self.info.get('city', 'Not found')}")
    
    handler = DataHandler(
        text="Python Programming",
        items=[10, 20, 30, 40, 50],
        info={"name": "Melanie", "age": 22, "city": "UNEMI"}
    )
    
    handler.display_data()