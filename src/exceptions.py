class CalculatorException(Exception):
    """
    An exception for all calculator errors.
    """


class InvalidSyntaxException(CalculatorException):
    """
    An exception for invalid syntax errors.
    """


class MathException(CalculatorException):
    """
    An exception for undefined math operations.
    """