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

