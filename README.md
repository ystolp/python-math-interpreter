pip# Python Math Interpreter

This is a CLI python math expression interpreter that reads string representing an expression, 
calculates it according to the operators priority and returns the answer.

## Supported operators:

        "+" - Plus - a+b -> returns the sum of "a" and "b"
        "-" - Minus - a-b -> returns the difference of "a" and "b"
        "*" - Times - a*b -> returns the product of "a" and "b"
        "/" - Divisions - a/b -> returns the quotient of "a" and "b"
        "%" - Modulo - a%b -> returns the remainder of the Euclidean division of "a" by "b"
        "^" - Exponents - a^b -> returns "a" in a power of "b"
        "!" - Factorial - a! -> returns the factorial of "a"
        "$" - Maximum - a$b -> returns the greater value between "a" and "b"
        "&" - Minimum - a&b -> returns the lower value between "a" and "b"
        "@" - Average - a@b -> returns the average value between "a" and "b"
        "~" - Negation - ~a -> returns the opposite signed value of "a" (works with -a to)
        "#" - SumDigits - a# -> returns the sum of the digits in "a" (works with floating point)

## Examples:

 + 5 + 6 = 11
 + 9 - 3 = 6
 + 3 * 5 = 15
 + 10 / 2 = 5
 + 10 % 3 = 1
 + 5 ^ 2 = 25
 + 3! = 6
 + 10 $ 7 = 10
 + 10 & 7 = 7
 + 10 @ 9 = 9.5
 + ~-3 = 3
 + 123# = 6

## Operators priority (from lowest to highest):
  + \+ , -
  + \* , /
  + ^
  + %
  + $ , & , @
  + ! , # , ~

* The priority of the operators can be changed using parentheses like here:
  + 2 + 2 * 2 = 6
  + (2 + 2) * 2 = 8
* Two operators of the same priority will be addressed from left to right:
  + 2 * 5 / 4 = 2.5
  + ~-3! = 6

# Interpretation Lifecycle

## Lexer

The lexer is the first step in the interpreter. 
It takes the input string, and creates a coresponding token for each recognized character in it, returning an iterator of tokens.
It also throws an exception if it sees an illegal charcter.

## Parser

The parser takes the iterator of tokens from the lexer and parses each token into a node of its type, building a tree using recursive descent.
It is also responsible for keeping the order according to the operators priority and raising exception if the syntax is invalid.

## Interpreter

The interpreter takes the tree the parser created, visits the nodes and interprets them into functions according to the node type and executes the functions recursively.
It is responsible for the operators logic, and can raise exception on logical errors (like an error for division by zero).

# Unit Testing

The project contains unit tests written using pytest for every step in the interpretation lifecycle (lexer, parser, interpreter)
and a global test file for diferent types of expressions (valid and invalid).

# Running The Project

The cli of the interpreter is run fron the entry point - main.py

+ for tests run:
    * pip install pytest
    * pytest -vv
+ to run the project:
    * python main.py
 
Requires Python 3.9+ and the pytest library for the tests.


  
  
