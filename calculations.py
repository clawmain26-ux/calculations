import math
from datetime import datetime


history = []


def log(operation, result):
    entry = f"[{datetime.now().strftime('%H:%M:%S')}] {operation} = {result}"
    history.append(entry)
    return result


def add(a, b):
    return log(f"{a} + {b}", a + b)


def subtract(a, b):
    return log(f"{a} - {b}", a - b)


def multiply(a, b):
    return log(f"{a} * {b}", a * b)


def divide(a, b):
    if b == 0:
        print("Error: Division by zero.")
        return None
    return log(f"{a} / {b}", a / b)


def power(base, exp):
    return log(f"{base} ^ {exp}", base ** exp)


def square_root(a):
    if a < 0:
        print("Error: Cannot take square root of a negative number.")
        return None
    return log(f"sqrt({a})", math.sqrt(a))


def percentage(value, percent):
    result = (value * percent) / 100
    return log(f"{percent}% of {value}", result)


def show_history():
    if not history:
        print("No calculations yet.")
    else:
        print("\n--- Calculation History ---")
        for entry in history:
            print(entry)
        print("---------------------------")


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def run_operation(choice):
    if choice == "1":
        a, b = get_number("Enter first number: "), get_number("Enter second number: ")
        print(f"Result: {add(a, b)}")
    elif choice == "2":
        a, b = get_number("Enter first number: "), get_number("Enter second number: ")
        print(f"Result: {subtract(a, b)}")
    elif choice == "3":
        a, b = get_number("Enter first number: "), get_number("Enter second number: ")
        print(f"Result: {multiply(a, b)}")
    elif choice == "4":
        a, b = get_number("Enter dividend: "), get_number("Enter divisor: ")
        result = divide(a, b)
        if result is not None:
            print(f"Result: {result}")
    elif choice == "5":
        base, exp = get_number("Enter base: "), get_number("Enter exponent: ")
        print(f"Result: {power(base, exp)}")
    elif choice == "6":
        a = get_number("Enter number: ")
        result = square_root(a)
        if result is not None:
            print(f"Result: {result}")
    elif choice == "7":
        value = get_number("Enter value: ")
        pct = get_number("Enter percentage: ")
        print(f"Result: {percentage(value, pct)}")
    elif choice == "8":
        show_history()
    elif choice == "9":
        print("Goodbye!")
        return False
    else:
        print("Invalid choice. Please select 1-9.")
    return True


MENU = """
=============================
       CALCULATOR MENU
=============================
 1. Add
 2. Subtract
 3. Multiply
 4. Divide
 5. Power
 6. Square Root
 7. Percentage
 8. View History
 9. Exit
=============================
"""


def main():
    print("Welcome to the Python Calculator!")
    while True:
        print(MENU)
        choice = input("Select an option (1-9): ").strip()
        if not run_operation(choice):
            break


if __name__ == "__main__":
    main()
