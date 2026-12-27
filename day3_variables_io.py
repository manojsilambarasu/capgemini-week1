"""
Challenge 84: Sparkathon India (Capgemini) — Week 1, Day 3
Topic: Variables, data types, and input/output.
"""


def main():
    print("=== Day 3: Variables, Data Types & Input/Output (Developer Profile Demo) ===")

    # 1. String inputs
    full_name = input("Enter your name: ").strip()
    if not full_name:
        print("Invalid input: name cannot be empty.")
        return

    city = input("Enter your city: ").strip()
    if not city:
        print("Invalid input: city cannot be empty.")
        return

    # 2. Integer input (daily coding goal in minutes)
    try:
        daily_minutes = int(input("Daily coding practice goal in minutes (1-600): ").strip())
    except ValueError:
        print("Invalid input: please enter a whole number for minutes.")
        return
    if daily_minutes < 1 or daily_minutes > 600:
        print("Invalid input: minutes must be between 1 and 600.")
        return

    # 3. Float input (target days per week)
    try:
        days_per_week = float(input("Days per week you will practise (0.5-7): ").strip())
    except ValueError:
        print("Invalid input: please enter a number for days per week.")
        return
    if days_per_week < 0.5 or days_per_week > 7:
        print("Invalid input: days per week must be between 0.5 and 7.")
        return

    # 4. Boolean input (whether Git is already installed)
    git_answer = input("Is Git installed on your computer? (yes/no): ").strip().lower()
    if git_answer not in ("yes", "y", "no", "n"):
        print("Invalid input: please type 'yes' or 'no'.")
        return
    has_git = git_answer in ("yes", "y")

    # Derived values
    weekly_minutes = round(daily_minutes * days_per_week, 1)
    weekly_hours = round(weekly_minutes / 60, 2)

    print("\n--- Practice Plan Summary ---")
    print(f"Name           : {full_name} (type: {type(full_name).__name__})")
    print(f"City           : {city} (type: {type(city).__name__})")
    print(f"Daily Goal     : {daily_minutes} min (type: {type(daily_minutes).__name__})")
    print(f"Days / Week    : {days_per_week} (type: {type(days_per_week).__name__})")
    print(f"Git Installed  : {has_git} (type: {type(has_git).__name__})")
    print(f"Weekly Total   : {weekly_minutes} min ({weekly_hours} hrs)")


if __name__ == "__main__":
    main()
