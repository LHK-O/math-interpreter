from src.operators import OPERATORS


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

            elif last_token_type == "NUMBER" or last_token_type == "PARENTHESES-RIGHT" or last_token_value == "!":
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


def parse(tokens: list) -> list:
    """
    Parses a list of tokens and returns a postfix expression as a list of tuples.

    tokens: list of tuples - The list of tokens to parse.
    return: list of tuples - The postfix expression as a list of tuples.
    """

    result = []
    stack_of_operators = []
    tokens = minus_types(tokens)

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
                raise ValueError("no matching parentheses.")
            stack_of_operators.pop()
        
    while stack_of_operators:
        if stack_of_operators[-1][0] == "PARENTHESES-LEFT":
            raise ValueError("no matching parentheses.")
        result.append(stack_of_operators.pop())

    return result