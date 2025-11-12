import sys

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Cannot divide by zero"
    return x / y

if len(sys.argv) != 4:
    print("Usage: calculator.py <num1> <num2> <operation>")
    sys.exit(1)

num1 = float(sys.argv[1])
num2 = float(sys.argv[2])
operation = sys.argv[3]

if operation == 'add':
    print(num1, "+", num2, "=", add(num1, num2))
elif operation == 'subtract':
    print(num1, "-", num2, "=", subtract(num1, num2))
elif operation == 'multiply':
    print(num1, "*", num2, "=", multiply(num1, num2))
elif operation == 'divide':
    print(num1, "/", num2, "=", divide(num1, num2))
else:
    print("Invalid operation")