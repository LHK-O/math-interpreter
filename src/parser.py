from src.operators import OPERATORS


def parse(tokens: list) -> list:
    """
    Parses a list of tokens and returns a postfix expression as a list of tuples.

    tokens: list of tuples - The list of tokens to parse.
    return: list of tuples - The postfix expression as a list of tuples.
    """

    result = []
    stack_of_operators = []

    for token_type, token_value in tokens:
        if token_type == "NUMBER":
            result.append((token_type, token_value))
        
        elif token_type == "OPERATOR":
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