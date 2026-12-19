# math-interpreter
Advanced math interpreter in Python.

## Project structure:
- [main.py](main.py) - handles the main math interpreter using all classes and functions listed here.

- [operators.py](src/operators.py) - handles all the operators the calculator use with their function, priority, and type.

- [lexer.py](src/lexer.py) - tokenizes the expression into tokens, a list of tuples where each tuple has the token's type and value.

- [parser.py](src/parser.py) - handles the convertion of a infix expression (in a list of tokens) into a postfix expression.

- [exceptions.py](src/exceptions.py) - handles the types of exceptions the expression can have, invalid syntax, or a math exception.

- [evaluator.py](src/evaluator.py) - handles the final calculation of the postfix math expression and returns the result.

- [calculator_test.py](tests/calculator_test.py) - handles all testing functions for the calculator including valid, invalid, basic, complex, and edge case expressions.


### By Lior