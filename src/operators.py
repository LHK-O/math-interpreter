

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

def maximum(a, b):
    return max(a, b)

def minimum(a, b):
    return min(a, b)

def average(a, b):
    return (a + b) / 2

def neg(a):
    return -a

def factorial(a):
    if a < 0:
        raise ValueError("Can't do factorial of a negative number.")
    if a == 0 or a == 1:
        return 1
    result = 1
    for i in range(2, a + 1):
        result *= i
    return result

OPERATORS = {
    "+": {"func": add, "priority": 1, "type": "binary-left"},
    "-": {"func": subtract, "priority": 1, "type": "binary-left"},
    "*": {"func": multiply, "priority": 2, "type": "binary-left"},
    "/": {"func": divide, "priority": 2, "type": "binary-left"},
    "^": {"func": power, "priority": 3, "type": "binary-right"},
    "%": {"func": modulus, "priority": 4, "type": "binary-left"},
    "$": {"func": maximum, "priority": 5, "type": "binary-left"},
    "&": {"func": minimum, "priority": 5, "type": "binary-left"},
    "@": {"func": average, "priority": 5, "type": "binary-left"},
    "~": {"func": neg, "priority": 6, "type": "unary-left"},
    "!": {"func": factorial, "priority": 6, "type": "unary-right"}
}