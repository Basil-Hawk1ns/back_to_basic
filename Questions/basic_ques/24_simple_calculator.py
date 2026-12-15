"""
Make a simple calculator that takes two numbers and an operator (+, -, *, /)
and prints the result.
"""


num1 = float(input("enter number 1 : "))
num2 = float(input("enter number 2 : "))

operation = input("enter an operation (+, -, *, /): ")

if operation == "+":
    print(num1 + num2)
elif operation == "-":
    print(num1 - num2)
elif operation == "*":
    print(num1 * num2)
elif operation == "/":
    if num2 == 0:
        print("Cannot divide by zero")
    else:
        print(num1 / num2)
else:
    print("Invalid operation")