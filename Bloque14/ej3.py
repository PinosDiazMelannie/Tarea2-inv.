"""
Exercise 14.3 - Combine two dictionaries with **
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 14.3: Combining Dictionaries with **")
    print("=" * 50)
    
    dict1 = {"a": 1, "b": 2}
    dict2 = {"c": 3, "d": 4}
    
    print(f"\nDictionary 1: {dict1}")
    print(f"Dictionary 2: {dict2}")
    
    combined = {**dict1, **dict2}
    
    print(f"\n📌 Combined: {{**dict1, **dict2}}")
    print(f"   Result: {combined}")
    
    print("\n📌 With overlapping keys:")
    dict3 = {"a": 1, "b": 2, "c": 3}
    dict4 = {"c": 99, "d": 4, "e": 5}
    
    print(f"  dict3: {dict3}")
    print(f"  dict4: {dict4}")
    
    # CORREGIDO: calcular primero el resultado
    combined_overlap = {**dict3, **dict4}
    print(f"  Combined: {combined_overlap}")
    
    print("\n💡 When keys overlap, the rightmost dictionary takes precedence")