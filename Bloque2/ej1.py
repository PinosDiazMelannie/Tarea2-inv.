"""
Exercise 2.1 - Declare variables of each simple and complex type
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 2.1: Variables of Each Type")
    print("=" * 50)
    
    print("\n📌 SIMPLE TYPES:")
    
    integer_var: int = 42
    float_var: float = 3.1416
    string_var: str = "Hello Python"
    boolean_var: bool = True
    none_var: None = None
    
    print(f"  int: {integer_var} ({type(integer_var).__name__})")
    print(f"  float: {float_var} ({type(float_var).__name__})")
    print(f"  str: '{string_var}' ({type(string_var).__name__})")
    print(f"  bool: {boolean_var} ({type(boolean_var).__name__})")
    print(f"  None: {none_var} ({type(none_var).__name__})")
    
    print("\n📌 COMPLEX TYPES:")
    
    list_var: list = [1, 2, 3, "python", True]
    tuple_var: tuple = (1, "hello", 3.14)
    dict_var: dict = {"name": "Melanie", "age": 22}
    set_var: set = {1, 2, 3, 4, 5}
    
    print(f"  list: {list_var} ({type(list_var).__name__})")
    print(f"  tuple: {tuple_var} ({type(tuple_var).__name__})")
    print(f"  dict: {dict_var} ({type(dict_var).__name__})")
    print(f"  set: {set_var} ({type(set_var).__name__})")