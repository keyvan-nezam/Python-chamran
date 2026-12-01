def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}


while True:
    try:
        num1 = float(input("Enter the first number: "))
        operator = input("Choose an operator (+, -, *, /): ")
        num2 = float(input("Enter the second number: "))

        if operator not in operations:
            print("Invalid operator!")
            continue

        if operator == "/" and num2 == 0:
            print("Cannot divide by zero!")
            continue

        result = operations[operator](num1, num2)

        print("Result:", result)

        again = input("Continue? (y/n): ").lower()

        if again != "y":
            print("Calculator closed. Goodbye!")
            break

    except ValueError:
        print("Please enter valid numbers!")

    except ZeroDivisionError:
        print("Cannot divide by zero!")
