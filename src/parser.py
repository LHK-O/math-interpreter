from src.operators import OPERATORS
from src.exceptions import InvalidSyntaxException


def minus_types(tokens: list) -> list:
    """
    Check all minuses in tokens and change their type to basic subtraction, unary or minus sign.

    tokens: list of tuples - The list of tokens to check.
    return: list of tuples - The list of tokens with updated minus types.
    """

    fixed_tokens = []
    last_token_type = None
    last_token_value = None

    for token_type, token_value in tokens:
        if token_value == "-":
            if last_token_type is None or last_token_type == "PARENTHESES-LEFT" or last_token_value == "-unary":
                new_token_value = "-unary"

            elif last_token_type == "NUMBER" or last_token_type == "PARENTHESES-RIGHT" or (last_token_type == "OPERATOR" and OPERATORS[last_token_value]["type"] == "unary-right"):
                new_token_value = "-"
            
            else:
                new_token_value = "-sign"

            fixed_tokens.append(("OPERATOR", new_token_value))
            last_token_type = "OPERATOR"
            last_token_value = new_token_value
            
        else:
            fixed_tokens.append((token_type, token_value))
            last_token_type = token_type
            last_token_value = token_value

    return fixed_tokens


def validate_tokens(tokens: list) -> None:
    """
    Validate the list of tokens to ensure they form a valid expression.

    tokens: list of tuples - The list of tokens to validate.
    Raises InvalidSyntaxException if the expression is invalid.
    """

    if not tokens:
        raise InvalidSyntaxException("Empty expression.")

    if tokens[0][0] == "OPERATOR" and OPERATORS[tokens[0][1]]["type"] != "unary-left":
        raise InvalidSyntaxException("Expression cannot start with a binary operator.")

    if tokens[-1][0] == "OPERATOR" and OPERATORS[tokens[-1][1]]["type"] != "unary-right":
        raise InvalidSyntaxException("Expression cannot end with a binary operator.")

    parentheses_count = 0
    last_token_type = None
    last_token_value = None

    for token_type, token_value in tokens:
        if token_type == "PARENTHESES-LEFT":
            parentheses_count += 1
            if last_token_type == "NUMBER" or last_token_type == "PARENTHESES-RIGHT" or (last_token_type == "OPERATOR" and OPERATORS[last_token_value]["type"] == "unary-right"):
                raise InvalidSyntaxException("Left Parentheses cannot follow right parentheses or a number.")
        
        elif token_type == "PARENTHESES-RIGHT":
            parentheses_count -= 1
            if parentheses_count < 0:
                raise InvalidSyntaxException("Mismatched parentheses.")
            elif last_token_type == "PARENTHESES-LEFT":
                raise InvalidSyntaxException("Empty parentheses are not allowed.")
            elif last_token_type == "OPERATOR" and OPERATORS[last_token_value]["type"] != "unary-right":
                raise InvalidSyntaxException("Right parentheses cannot follow an operator.")

        elif token_type == "NUMBER":
            if last_token_type == "NUMBER":
                raise InvalidSyntaxException("Two numbers in a row are not allowed.")
            elif last_token_type == "PARENTHESES-RIGHT":
                raise InvalidSyntaxException("A number cannot follow a closing parenthesis without an operator.")
            elif last_token_type == "OPERATOR" and OPERATORS[last_token_value]["type"] == "unary-right":
                raise InvalidSyntaxException("A number cannot follow a factorial.")

        elif token_type == "OPERATOR":
            operator_type = OPERATORS[token_value]["type"]
            if operator_type == "binary-left":
                if last_token_type != "NUMBER" and last_token_type != "PARENTHESES-RIGHT" and not (last_token_type == "OPERATOR" and OPERATORS[last_token_value]["type"] == "unary-right"):
                    raise InvalidSyntaxException("Binary operator must follow a number or closing parenthesis.")
            
            elif operator_type == "unary-left":
                if last_token_type == "NUMBER" or last_token_type == "PARENTHESES-RIGHT" or (last_token_type == "OPERATOR" and OPERATORS[last_token_value]["type"] == "unary-right"):
                    raise InvalidSyntaxException("Unary operator cannot follow a number or closing parenthesis.")
                elif token_value == "~" and last_token_value in ("~", "-unary", "-sign"):
                    raise InvalidSyntaxException("Tilda cannot go after or before another tilda or unary minus.")
            
            elif operator_type == "unary-right":
                if last_token_type != "NUMBER" and last_token_type != "PARENTHESES-RIGHT" and not (last_token_type == "OPERATOR" and OPERATORS[last_token_value]["type"] == "unary-right"):
                    raise InvalidSyntaxException("Unary right operator must follow a number or a closing parenthesis.")

        last_token_type = token_type
        last_token_value = token_value

    if parentheses_count != 0:
        raise InvalidSyntaxException("No matching parentheses.")


def parse(tokens: list) -> list:
    """
    Parses a list of tokens and returns a postfix expression as a list of tuples.

    tokens: list of tuples - The list of tokens to parse.
    return: list of tuples - The postfix expression as a list of tuples.
    """

    result = []
    stack_of_operators = []
    tokens = minus_types(tokens)

    validate_tokens(tokens)

    for token_type, token_value in tokens:
        if token_type == "NUMBER":
            result.append((token_type, token_value))
        
        elif token_type == "OPERATOR":
            if OPERATORS[token_value]["type"] != "unary-left":
                while (stack_of_operators and stack_of_operators[-1][0] == "OPERATOR" and OPERATORS[stack_of_operators[-1][1]]["priority"] >= OPERATORS[token_value]["priority"]):
                    result.append(stack_of_operators.pop())
            stack_of_operators.append((token_type, token_value))
        
        elif token_type == "PARENTHESES-LEFT":
            stack_of_operators.append((token_type, token_value))
        
        elif token_type == "PARENTHESES-RIGHT":
            while stack_of_operators and stack_of_operators[-1][0] != "PARENTHESES-LEFT":
                result.append(stack_of_operators.pop())
            if not stack_of_operators:
                raise InvalidSyntaxException("no matching parentheses.")
            stack_of_operators.pop()
        
    while stack_of_operators:
        if stack_of_operators[-1][0] == "PARENTHESES-LEFT":
            raise InvalidSyntaxException("no matching parentheses.")
        result.append(stack_of_operators.pop())

    return result