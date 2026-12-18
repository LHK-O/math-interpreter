import pytest

from src.lexer import tokenize
from src.parser import parse
from src.evaluator import evaluate
from src.exceptions import InvalidSyntaxException, MathException


def calculate(expression: str) -> float:
    return evaluate(parse(tokenize(expression)))

"""
Five invalid input tests
"""

@pytest.mark.parametrize("expression", [
    "3^*2",
    "aldjflkajds",
    "",
    "   ",
    "-~3",
])
def test_invalid_syntax(expression):
    with pytest.raises(InvalidSyntaxException):
        calculate(expression)


"""
15 simple expression tests.
"""

@pytest.mark.parametrize("expression, result", [
    ("3+5", 8.0),
    ("2^3", 8.0),
    ("-2^2", -4.0),
    ("2+-4", -2.0),
    ("4!", 24.0),
    ("15/3", 5.0),
    ("8-4", 4.0),
    ("10%5", 0.0),
    ("45$5", 45.0),
    ("45&5", 5.0),
    ("100@50", 75.0),
    ("2^-3", 0.125),
    ("2*-3", -6.0),
    ("~-3", 3.0),
    ("2---2", 0.0),
])
def test_simple_expressions(expression, result):
    assert calculate(expression) == pytest.approx(result)