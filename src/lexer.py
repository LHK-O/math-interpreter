from src.operators import OPERATORS

def tokenize(expression: str) -> list:
    """
    Tokenizes an expression into a list of tuples(tokens).

    expression: str - The expression to tokenize.
    return: list[tuple[str, str | float]] - A list of tuples with the token type and value.
    """
    tokens = []

    for char in expression:
        if char.isspace():
            continue
        if char.isdigit():
            tokens.append(("NUMBER", float(char)))
        elif char in OPERATORS:
            tokens.append(("OPERATOR", char))
        elif char == "(":
            tokens.append(("PARENTHESES-LEFT", char))
        elif char == ")":
            tokens.append(("PARENTHESES-RIGHT", char))

        else:
            raise ValueError(f"Invalid character: {char}")
    return tokens