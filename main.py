from src.lexer import tokenize
from src.parser import parse
from src.evaluator import evaluate


def main():
    """
    A user input loop that takes an input from the user, then tokenize the expression,
    turnes it into postfix expression with the parser,
    calculates the result from the evaluator, then output the result.
    """

    print("Advanced Math Calculator:")
    print("Enter quit to exit.")

    while True:
        expression = input("Enter expression: ")

        if expression.strip().lower() == "quit":
            break

        try:
            result = evaluate(parse(tokenize(expression)))
            print(result)
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
