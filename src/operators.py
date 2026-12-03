

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

OPERATORS = {
    "+": {"func": add, "priority": 1, "type": "binary"},
    "-": {"func": subtract, "priority": 1, "type": "binary"},
    "*": {"func": multiply, "priority": 2, "type": "binary"},
    "/": {"func": divide, "priority": 2, "type": "binary"}
}