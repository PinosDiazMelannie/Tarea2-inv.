"""
Exercise 3.3 - Evaluate expression with operator precedence
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 3.3: Operator Precedence")
    print("=" * 50)
    
    expression = "2 + 1 * 2 % 2 + (2**1) // 2"
    print(f"\nExpression: {expression}")
    
    print("\n📌 EVALUATION STEP BY STEP:")
    print("  1. Parentheses: (2**1) = 2")
    print("  2. Modulo: 2 % 2 = 0")
    print("  3. Multiplication: 1 * 0 = 0")
    print("  4. Division: 2 // 2 = 1")
    print("  5. Addition: 2 + 0 + 1 = 3")
    
    result = 2 + 1 * 2 % 2 + (2**1) // 2
    
    print(f"\n🎯 RESULT: {result}")