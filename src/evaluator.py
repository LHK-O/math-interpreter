from src.operators import OPERATORS
from src.exceptions import InvalidSyntaxException


def evaluate(tokens: list) -> float:
    """
    Calculate the final result of the expression from the postfix tokens list.

    tokens: list of the postfix expression.
    return: the result of the expression in float number.
    raises InvalidSyntaxException if the expression is invalid.
    """
    stack = []

    if not tokens:
        raise InvalidSyntaxException("Empty expression.")

    for token_type, token_value in tokens:
        if token_type == "NUMBER":
            stack.append(token_value)

        elif token_type == "OPERATOR":
            operator_type = OPERATORS[token_value]["type"]
            operator_function = OPERATORS[token_value]["func"]

            if operator_type in ("unary-right", "unary-left"):
                if len(stack) > 0:
                    result = operator_function(stack.pop())
                    stack.append(result)
                else:
                    raise InvalidSyntaxException("Cannot make a unary operation without a number.")

            elif operator_type == "binary-left":
                if len(stack) > 1:
                    b = stack.pop()
                    a = stack.pop()
                    result = operator_function(a, b)
                    stack.append(result)
                else:
                    raise InvalidSyntaxException("Cannot make a binary operation without two numbers.")

    if len(stack) != 1:
        raise InvalidSyntaxException("Invalid postfix expression")

    return float(stack[0])
