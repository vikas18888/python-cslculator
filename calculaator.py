# calculator.py

import operations
from datetime import datetime

def log_operation(op_str, result):
    with open("log.txt", "a") as log_file:
        log_file.write(f"{datetime.now()} - {op_str} = {result}\n")

def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number. Please enter again.")

def main():
    print("Welcome to the Command-Line Calculator!")
    
    operations_map = {
        "+": operations.add,
        "-": operations.subtract,
        "*": operations.multiply,
        "/": operations.divide,
        "%": operations.modulus,
        "**": operations.power
    }

    while True:
        print("\nAvailable operations: +, -, *, /, %, **")
        op = input("Enter operation (or 'q' to quit): ").strip()
        
        if op == 'q':
            print("Thanks for using the calculator!")
            break

        if op not in operations_map:
            print("Invalid operation. Try again.")
            continue

        num1 = get_float("Enter first number: ")
        num2 = get_float("Enter second number: ")

        try:
            result = operations_map[op](num1, num2)
            op_str = f"{num1} {op} {num2}"
            print(f"Result: {result}")
            log_operation(op_str, result)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
