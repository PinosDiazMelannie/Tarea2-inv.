"""
Exercise 7.2 - Function that sums all elements of a list using *args
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 7.2: Sum with *args")
    print("=" * 50)
    
    def sum_all(*args) -> float:
        return sum(args)
    
    print("\nExamples:")
    print(f"  sum_all(1, 2, 3) = {sum_all(1, 2, 3)}")
    print(f"  sum_all(10, 20, 30, 40) = {sum_all(10, 20, 30, 40)}")
    print(f"  sum_all(5) = {sum_all(5)}")
    print(f"  sum_all(1, 2, 3, 4, 5, 6, 7, 8, 9, 10) = {sum_all(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)}")