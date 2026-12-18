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


"""
20 complex expression tests.
"""

@pytest.mark.parametrize("expression, result", [
    ("((2+3)*4)-(6/2)+5^2+10", 52.0),
    ("10+2*(3+4)-(8%3)^2+12/4", 23.0),
    ("(10+5)*2-(3!+4)/2+2^3", 33.0),
    ("((4!/6)+2^3)*(10-7)+4", 40.0),
    ("(12$20)+(8&15)-(10@20)+5", 18.0),
    ("3*(4+5)-(2^4/4)+10/2+1", 29.0),
    ("((5!-20)/10)+(3^2*2)-8", 20.0),
    ("100/(2+3)+(4*5)-10+2^2", 34.0),
    ("(15%4)*(6+4)+(2^3)-12/3", 34.0),
    ("~(3+2)*(4-8)+(10/2)+3^2", 34.0),
    ("((6+4)@(20+10))*2-5+3!", 41.0),
    ("(3!*2)+(4!/3)-(2^2)+10", 26.0),
    ("((18/3)+4)*(12&5)-10+2", 42.0),
    ("(2.5+3.5)*(4.0-1.5)+5*2", 25.0),
    ("((8-3)*(2+2))/4+3^2+10", 24.0),
    ("(50$30)/(2+3)+(4*3)-2^3", 14.0),
    ("2*(3+(4*(5-2)))-10+4!/6", 24.0),
    ("((7+3)^2/25)+(16/4)*2+5", 17.0),
    ("(9%4)+(10%3)+(15%6)*2+8", 16.0),
    ("((14$9)-(6&11))*(2+3)+10", 50.0),
])
def test_complex_expressions(expression, result):
    assert calculate(expression) == pytest.approx(result)


"""
valid edge case tests.
"""

@pytest.mark.parametrize("expression, result", [
    ("10-3-2", 5.0),
    ("24/ 6/2", 2.0),
    ("20/4*2", 10.0),
    ("---5", -5.0),
    ("-- --5", 5.0),
    ("5----2", 7.0),
    ("0!", 1.0),
    ("(3! )!", 720.0),
    ("~(4!)", -24.0),
    ("~(-5)", 5.0),
    ("((( (2+3)))  )", 5.0),
    ("((2+(3* (4-1)))+5)", 16.0),
    ("( ((10-2)/2)^2)", 16.0),
])
def test_edge_cases_valid(expression, result):
    assert calculate(expression) == pytest.approx(result)


"""
invalid edge case tests.
"""

@pytest.mark.parametrize("expression", [
    "5/0",
    "10/(5-5)",
    "10%0",
    "(-3)!",
    "2.5!",
    "(-2)^0.5",
    "5/(1-3+2*1)",
])
def test_math_errors(expression):
    with pytest.raises(MathException):
        calculate(expression)
