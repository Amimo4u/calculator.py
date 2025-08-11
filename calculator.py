num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))

operation = input("Enter operation: ")

if operation == "+":
    result = num1 + num2

elif operation == "-":
    result = num1 - num2

elif operation == "*":
    result = num1 * num2

elif operation == "/":
    if num1 > 0:
        result = num1 / num2
    else:
        result = "Error"

else:
    result = "Invalid Operation"

print(result)

