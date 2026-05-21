"""
Exercise 0.1 - Identify 5 classes for a library system
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 0.1: Library System Classes")
    print("=" * 50)
    
    classes = ["Book", "User", "Loan", "Author", "Category"]
    
    print("\n5 classes to model a library system:")
    for cls in classes:
        print(f"  • {cls}")
    
    print("\nExplanation:")
    print("  - Book: represents books in the library")
    print("  - User: represents library members")
    print("  - Loan: represents book borrowing transactions")
    print("  - Author: represents book authors")
    print("  - Category: represents book genres/categories")