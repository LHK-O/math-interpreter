from src.operators import OPERATORS
from src.exceptions import InvalidSyntaxException


def tokenize(expression: str) -> list:
    """
    Tokenizes an expression into a list of tuples(tokens).

    checks for invalid characters and raises a InvalidSyntaxException if any are found.

    expression: str - The expression to tokenize.
    return: list[tuple[str, str | float]] - A list of tuples with the token type and value.
    """
    tokens = []
    i = 0
    n = len(expression)

    while i < n:
        if expression[i].isspace():
            i += 1
            continue

        if expression[i].isdigit() or expression[i] == ".":
            full_number = ""
            number_of_dots = 0
            while i < n and (expression[i].isdigit() or expression[i] == "."):
                full_number += expression[i]

                if expression[i] == ".":
                    number_of_dots += 1
                    if number_of_dots > 1:
                        raise InvalidSyntaxException(f"Invalid number format: {full_number}")
                i += 1

            if full_number == ".":
                raise InvalidSyntaxException("Invalid number format: '.' is not a valid number.")
            
            tokens.append(("NUMBER", float(full_number)))

        
        elif expression[i] in OPERATORS:
            tokens.append(("OPERATOR", expression[i]))
            i += 1
        
        elif expression[i] == "(":
            tokens.append(("PARENTHESES-LEFT", expression[i]))
            i += 1
        elif expression[i] == ")":
            tokens.append(("PARENTHESES-RIGHT", expression[i]))
            i += 1

        else:
            raise InvalidSyntaxException(f"Invalid character: {expression[i]}")

    return tokens