# math-interpreter
Advanced math interpreter in Python.

The calculator works by getting the input from the user, then turns it into tokens, converts the infix expression given by the user into a postfix expression (for easier evaluation), then calculates the result of the expression, all while checking for any exceptions during the entire process.

## Project structure:
- [main.py](main.py) - handles the main math interpreter using all classes and functions listed here.

- [operators.py](src/operators.py) - handles all the operators the calculator use with their function, priority, and type.

- [lexer.py](src/lexer.py) - tokenizes the expression into tokens, a list of tuples where each tuple has the token's type and value.

- [parser.py](src/parser.py) - handles the convertion of a infix expression (in a list of tokens) into a postfix expression.

- [exceptions.py](src/exceptions.py) - handles the types of exceptions the expression can have, invalid syntax, or a math exception.

- [evaluator.py](src/evaluator.py) - handles the final calculation of the postfix math expression and returns the result.

- [calculator_test.py](tests/calculator_test.py) - handles all testing functions for the calculator including valid, invalid, basic, complex, and edge case expressions.


## User Manual:
To install and use the calculator follow these steps:
1. The python version should be 3.14, and pytest version 9.1.1 to run tests.
2. clone the repository.
3. to run the calculator open the terminal and type the command "python main.py".
4. write any math expression and hit enter to see the result or the exception (if the expression is invalid).
5. type and enter "quit" to get out of the calculator.
6. to run the tests use the command "python -m pytest -v".

### By Lior