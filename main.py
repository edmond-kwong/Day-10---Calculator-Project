from art import logo

def add(n1, n2):
    return n1 + n2

# TODO: Write out the other 3 functions - subtract, multiply and divide.
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1 / n2

# TODO: Add these 4 functions into a dictionary as the values. Keys = "+", "-", "*", "/"
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

# TODO: Use the dictionary operations to perform the calculations. Multiply 4 * 8 using the dictionary.
# print(operations["*"](4,8))

while True:
    print(logo)
    repeat = True

    num1 = float(input("What's the first number?: "))

    while repeat:
        for symbol in operations:
            print(symbol)
        operator = input("Pick an operation: ")
        num2 = float(input("What's the next number?: "))

        if operator in operations:
            result = operations[operator](num1, num2)
            print(f"{num1} {operator} {num2} = {result}")
        else:
            result = float(0)
            print(f"{num1} undefined {num2} = {result}")

        cont = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation: ")
        if cont == "y":
            num1 = result
        else:
            repeat = False
