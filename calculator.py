def calculate(num1, num2, operation):

    if operation == "+":
        result = num1 + num2

    elif operation == "-":
        result = num1 - num2

    elif operation == "*":
        result = num1 * num2

    elif operation == "/":
        if num2 == 0:
            return "Error: Cannot divide by zero"

        result = num1 / num2

    else:
        return "Invalid operation"

    return result


number1 = float(input("Enter first number: "))
number2 = float(input("Enter second number: "))

operation = input("Choose operation (+, -, *, /): ")

answer = calculate(number1, number2, operation)

print("Result:", answer)
