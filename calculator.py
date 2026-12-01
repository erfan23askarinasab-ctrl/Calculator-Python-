def calculator():
    print("=== Simple Python Calculator ===")
    print("Operations: +  -  *  /")

    try:
        first_number = float(input("Enter the first number: "))
        operator = input("Choose an operation (+, -, *, /): ").strip()
        second_number = float(input("Enter the second number: "))

        match operator:
            case "+":
                result = first_number + second_number
            case "-":
                result = first_number - second_number
            case "*":
                result = first_number * second_number
            case "/":
                if second_number == 0:
                    print("Error: Division by zero is not allowed.")
                    return
                result = first_number / second_number
            case _:
                print("Error: Invalid operation.")
                return

        print(f"Result: {result}")

    except ValueError:
        print("Error: Please enter valid numbers.")


if __name__ == "__main__":
    calculator()
