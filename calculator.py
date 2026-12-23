import math

history = []


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b


def power(a, b):
    return a ** b


def square_root(a):
    if a < 0:
        return "Error: Cannot calculate square root of a negative number!"
    return math.sqrt(a)


def remainder(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a % b


def percentage(a, b):
    return (a * b) / 100


def show_history():
    if not history:
        print("\nNo calculations yet.")
    else:
        print("\n--- Calculation History ---")
        for item in history:
            print(item)


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a number.")


def calculator():
    while True:
        print("\n==========================")
        print("       PYTHON CALCULATOR")
        print("==========================")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Power (**)")
        print("6. Square Root (√)")
        print("7. Remainder (%)")
        print("8. Percentage")
        print("9. Show History")
        print("10. Clear History")
        print("0. Exit")
        print("==========================")

        choice = input("Choose an option: ")

        if choice == "0":
            print("Thank you for using the calculator!")
            break
        elif choice == "9":
            show_history()
            continue
        elif choice == "10":
            history.clear()
            print("History cleared!")
            continue
        elif choice in ["1", "2", "3", "4", "5", "7", "8"]:
            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")

            if choice == "1":
                result, operation = add(num1, num2), "+"
            elif choice == "2":
                result, operation = subtract(num1, num2), "-"
            elif choice == "3":
                result, operation = multiply(num1, num2), "*"
            elif choice == "4":
                result, operation = divide(num1, num2), "/"
            elif choice == "5":
                result, operation = power(num1, num2), "**"
            elif choice == "7":
                result, operation = remainder(num1, num2), "%"
            else:
                result, operation = percentage(num1, num2), "% of"

            if isinstance(result, (int, float)):
                print("Result:", result)
                history.append(f"{num1} {operation} {num2} = {result}")
            else:
                print(result)
        elif choice == "6":
            num = get_number("Enter a number: ")
            result = square_root(num)
            if isinstance(result, (int, float)):
                print("Result:", result)
                history.append(f"√{num} = {result}")
            else:
                print(result)
        else:
            print("Invalid option! Please choose again.")


if __name__ == "__main__":
    calculator()
