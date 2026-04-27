from art import logo

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

print(logo)
first_num = 0
use_last = 'n'
while True:
    if use_last == 'n':
        first_num = input("Enter the first number: ")
    operation = input("Enter the operation: +, -, *, or /\n")
    second_num = input("Enter another number: ")
    first_num = operations[operation](int(first_num), int(second_num))
    print(first_num)
    use_last = input("Do you want to continue working on the previous result? (y/n)\n").lower()