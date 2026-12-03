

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

def power(a, b):
    return a ** b

def modulus(a, b):
    if b == 0:
        raise ValueError("Cannot perform modulus by zero.")
    return a % b

def max(a, b):
    return max(a, b)

def min(a, b):
    return min(a, b)

OPERATORS = {
    "+": {"func": add, "priority": 1, "type": "binary"},
    "-": {"func": subtract, "priority": 1, "type": "binary"},
    "*": {"func": multiply, "priority": 2, "type": "binary"},
    "/": {"func": divide, "priority": 2, "type": "binary"},
    "^": {"func": power, "priority": 3, "type": "binary"},
    "%": {"func": modulus, "priority": 4, "type": "binary"},
    "$": {"func": max, "priority": 5, "type": "binary"},
    "&": {"func": min, "priority": 5, "type": "binary"}
}