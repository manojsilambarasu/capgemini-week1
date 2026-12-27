"""
Challenge 84: Sparkathon India (Capgemini) — Week 1, Day 4
Topic: Five conditional and loop exercises.
"""


def exercise_1_sign_checker():
    """Exercise 1 (if/elif/else): Check if a number is positive, negative, or zero."""
    print("\n[Exercise 1] Positive, Negative, or Zero")
    try:
        num = float(input("Enter any number: ").strip())
    except ValueError:
        print("Invalid input: please enter a valid number.")
        return
    if num > 0:
        print(f"{num} is POSITIVE.")
    elif num < 0:
        print(f"{num} is NEGATIVE.")
    else:
        print("The number is ZERO.")


def exercise_2_grade_calculator():
    """Exercise 2 (if/elif/else): Convert marks (0-100) into a grade."""
    print("\n[Exercise 2] Grade Calculator")
    try:
        marks = float(input("Enter marks (0-100): ").strip())
    except ValueError:
        print("Invalid input: please enter a numeric score.")
        return
    if marks < 0 or marks > 100:
        print("Invalid input: marks must be between 0 and 100.")
    elif marks >= 90:
        print(f"Marks {marks} -> Grade: A")
    elif marks >= 75:
        print(f"Marks {marks} -> Grade: B")
    elif marks >= 60:
        print(f"Marks {marks} -> Grade: C")
    elif marks >= 40:
        print(f"Marks {marks} -> Grade: D")
    else:
        print(f"Marks {marks} -> Grade: F (Needs improvement)")


def exercise_3_factorial():
    """Exercise 3 (for loop): Calculate factorial of a non-negative integer."""
    print("\n[Exercise 3] Factorial Calculator")
    try:
        n = int(input("Enter a non-negative integer (0-20): ").strip())
    except ValueError:
        print("Invalid input: please enter a whole number.")
        return
    if n < 0 or n > 20:
        print("Invalid input: please enter a whole number between 0 and 20.")
        return
    result = 1
    for i in range(2, n + 1):
        result *= i
    print(f"{n}! = {result}")


def exercise_4_prime_checker():
    """Exercise 4 (for loop): Check whether an integer is prime."""
    print("\n[Exercise 4] Prime Number Checker")
    try:
        n = int(input("Enter an integer: ").strip())
    except ValueError:
        print("Invalid input: please enter a whole number.")
        return
    if n <= 1:
        print(f"{n} is NOT a prime number.")
        return
    is_prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
    if is_prime:
        print(f"{n} IS a prime number.")
    else:
        print(f"{n} is NOT a prime number.")


def exercise_5_fibonacci():
    """Exercise 5 (while loop): Print the first N terms of the Fibonacci sequence."""
    print("\n[Exercise 5] Fibonacci Sequence")
    try:
        count = int(input("How many Fibonacci terms? (1-30): ").strip())
    except ValueError:
        print("Invalid input: please enter a whole number.")
        return
    if count < 1 or count > 30:
        print("Invalid input: please enter a number between 1 and 30.")
        return
    a, b = 0, 1
    terms = []
    i = 0
    while i < count:
        terms.append(str(a))
        a, b = b, a + b
        i += 1
    print(f"First {count} Fibonacci terms: {', '.join(terms)}")


def main():
    print("=== Day 4: Five Conditional and Loop Exercises ===")
    print("Choose an exercise (1-5), or 'a' to run all five:")
    print("  1. Positive, Negative, or Zero")
    print("  2. Grade Calculator")
    print("  3. Factorial Calculator")
    print("  4. Prime Number Checker")
    print("  5. Fibonacci Sequence")
    choice = input("Your choice: ").strip().lower()

    exercises = {
        "1": exercise_1_sign_checker,
        "2": exercise_2_grade_calculator,
        "3": exercise_3_factorial,
        "4": exercise_4_prime_checker,
        "5": exercise_5_fibonacci,
    }

    if choice == "a":
        for fn in exercises.values():
            fn()
    elif choice in exercises:
        exercises[choice]()
    else:
        print("Invalid choice: please enter 1, 2, 3, 4, 5, or a.")


if __name__ == "__main__":
    main()
