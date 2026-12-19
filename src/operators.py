from src.exceptions import MathException


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of a and b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the multiplication of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Divide a by b and return the result. Raises ValueError if b is zero."""
    if b == 0:
        raise MathException("Cannot divide by zero.")
    return a / b


def power(a: float, b: float) -> float:
    """Raise a to the power of b and return the result."""
    if a == 0 and b < 0:
        raise MathException("Cannot raise zero to a negative power (division by zero).")
    try:
        result = a ** b
    except OverflowError:
        raise MathException("The result is too big for float number.")
    if isinstance(result, complex):
        raise MathException("The result returned a complex number.")
    return result


def modulus(a: float, b: float) -> float:
    """Return the modulus of a and b. Raises ValueError if b is zero."""
    if b == 0:
        raise MathException("Cannot perform modulus by zero.")
    return a % b


def maximum(a: float, b: float) -> float:
    """Return the maximum of a and b."""
    return a if a > b else b


def minimum(a: float, b: float) -> float:
    """Return the minimum of a and b."""
    return a if a < b else b


def average(a: float, b: float) -> float:
    """Return the average of a and b."""
    return (a + b) / 2


def neg(a: float) -> float:
    """Return the negation of a."""
    return -a


def factorial(a: float) -> int:
    """
    Return the factorial of a.
    Raises ValueError if a is negative.
    Raises ValueError if a is not an integer.
    """
    if a < 0:
        raise MathException("Can't do factorial of a negative number.")
    if a == 0 or a == 1:
        return 1
    if a % 1 != 0:
        raise MathException("Factorial is only defined for integers.")
    a = int(a)
    result = 1
    for i in range(2, a + 1):
        result *= i
    return result


def sum_of_digits(a: float) -> float:
    """
    Return the sum of digits of a number.
    Raises math exception if the nubmer is negative.
    """
    if a < 0:
        raise MathException("Number must be positive to do the sum of digits.")

    result = 0
    for char in str(a):
        if char.isdigit():
            result += int(char)

    return float(result)


OPERATORS = {
    "+": {"func": add, "priority": 1, "type": "binary-left"},
    "-": {"func": subtract, "priority": 1, "type": "binary-left"},
    "*": {"func": multiply, "priority": 2, "type": "binary-left"},
    "/": {"func": divide, "priority": 2, "type": "binary-left"},
    "-unary": {"func": neg, "priority": 2.5, "type": "unary-left"},
    "^": {"func": power, "priority": 3, "type": "binary-left"},
    "%": {"func": modulus, "priority": 4, "type": "binary-left"},
    "$": {"func": maximum, "priority": 5, "type": "binary-left"},
    "&": {"func": minimum, "priority": 5, "type": "binary-left"},
    "@": {"func": average, "priority": 5, "type": "binary-left"},
    "~": {"func": neg, "priority": 6, "type": "unary-left"},
    "!": {"func": factorial, "priority": 6, "type": "unary-right"},
    "#": {"func": sum_of_digits, "priority": 6, "type": "unary-right"},
    "-sign": {"func": neg, "priority": 7, "type": "unary-left"}
}