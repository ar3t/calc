import sys
import math

#!/usr/bin/env python3
"""
Simple Calculator CLI

Supports:
- add (+)
- subtract (-)
- multiply (*)
- divide (/)
- power (**)
- square root (sqrt)

Run and follow the menu prompts. Enter 'q' at any numeric prompt to quit.
"""


def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return a / b

def power(a: float, b: float) -> float:
    return a ** b

def sqrt(a: float) -> float:
    if a < 0:
        raise ValueError("Square root of negative number is not supported (use complex numbers).")
    return math.sqrt(a)

def get_number(prompt: str) -> float:
    while True:
        s = input(prompt).strip()
        if s.lower() == 'q':
            print("Exiting.")
            sys.exit(0)
        try:
            return float(s)
        except ValueError:
            print("Invalid number. Enter a numeric value or 'q' to quit.")

def main():
    menu = (
        "\nSimple Calculator\n"
        "1) Add (+)\n"
        "2) Subtract (-)\n"
        "3) Multiply (*)\n"
        "4) Divide (/)\n"
        "5) Power (**)\n"
        "6) Square root (sqrt)\n"
        "7) Quit\n"
    )

    actions = {
        '1': ("Add", add, 2),
        '2': ("Subtract", subtract, 2),
        '3': ("Multiply", multiply, 2),
        '4': ("Divide", divide, 2),
        '5': ("Power", power, 2),
        '6': ("Square root", sqrt, 1),
        '7': ("Quit", None, 0),
    }

    while True:
        print(menu)
        choice = input("Choose an option (1-7): ").strip()
        if choice not in actions:
            print("Invalid choice. Please choose 1-7.")
            continue
        name, func, arity = actions[choice]
        if choice == '7':
            print("Goodbye.")
            break

        try:
            if arity == 1:
                a = get_number("Enter number: ")
                result = func(a)
                print(f"{name} result: {result}")
            else:
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")
                result = func(a, b)
                print(f"{name} result: {result}")
        except ZeroDivisionError as zde:
            print("Error:", zde)
        except ValueError as ve:
            print("Error:", ve)
        except Exception as e:
            print("Unexpected error:", e)

if __name__ == "__main__":
    main()