"""
Exercise 5.2 - Assign letter grade (A,B,C,D) based on numeric score
Author: Melanie Pinos
"""

def run():
    print("\n" + "=" * 50)
    print("Exercise 5.2: Letter Grade")
    print("=" * 50)
    
    while True:
        try:
            score = float(input("\nEnter score (0-100): "))
            if 0 <= score <= 100:
                break
            else:
                print("Score must be between 0 and 100")
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    print("\n📊 Grade:")
    
    if score >= 90:
        print(f"  Score {score} → A (Excellent)")
    elif score >= 80:
        print(f"  Score {score} → B (Good)")
    elif score >= 70:
        print(f"  Score {score} → C (Fair)")
    else:
        print(f"  Score {score} → D (Needs Improvement)")