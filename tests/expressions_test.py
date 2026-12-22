import pytest

from interpreter import Interpreter
from lexer import Lexer
from parser import Parser


def test_syntax_error():
    invalid_expressions = ["67676---", "(456+9*12", "3+-*9", "!2+0.8", "34-12$(^7)"]
    for expr in invalid_expressions:
        with pytest.raises(Exception) as excinfo:
            lexer = Lexer(expr)
            tokens = lexer.generate_tokens()
            parser = Parser(tokens)
            tree = parser.parse()
            interpreter = Interpreter()
            value = interpreter.visit(tree)
        assert excinfo.value.args[0] == "Invalid Syntax"


@pytest.mark.parametrize(
    "expression,expected_output",
    [
        ("2+2", 4.0),
        ("5-2", 3.0),
        ("5*5", 25.0),
        ("10/5", 2.0),
        ("10%3", 1.0),
        ("8$6", 8.0),
        ("8&6", 6.0),
        ("10@5", 7.5),
        ("~3", -3.0),
        ("3!", 6.0),
        ("-3", -3.0),
        ("2+2*2", 6.0),
        ("(2+2)*2", 8.0),
        ("5^2", 25.0),
        ("4*7$8", 32.0),
        ("123.2#", 8.0),
    ],
)
def test_valid_expression(expression, expected_output):
    lexer = Lexer(expression)
    tokens = lexer.generate_tokens()
    parser = Parser(tokens)
    tree = parser.parse()
    interpreter = Interpreter()
    result = interpreter.visit(tree)
    assert result.value == expected_output


@pytest.mark.parametrize(
    "expression,expected_output",
    [
        ("2+2-2-2+4-~-(8+16)+24+123#", 10.0),
        ("3!+4*5-10/2+(8$12)&10", 31.0),
        ("(10@20)+3^2*2-4!/(2+4)", 29.0),
        ("~5+15*(6&9)-(18%5)^2+1", 77.0),
        ("4!/(2^3)+7*(10$4)-(6@10)", 65.0),
        ("100/(5*2)+3!*(4-1)-(12&8)", 20.0),
        ("(3+2)!/(4*5)+15%4*3^2-7", 26.0),
        ("~-(4+6)*2+(20@30)-(15$9)", 30.0),
        ("2^3^2-100*(5&2)+4!/(3+3)", -132.0),
        ("18%5+4!-(6@14)*(2^2)+11", -2.0),
        ("((12$8)+(6&10))*2-3!+15/3", 35.0),
        ("50-(4!+6)/(5*2)+(9@15)^2", 191.0),
        ("~3*4+20/(2+3)+(14&9)*3!", 46.0),
        ("(2+1)!^2-10*(8$3)+(24%7)", -41.0),
        ("120/4!+(10@20)-(5&12)*3+2", 7.0),
        ("~-(3!+4)+(16/4)^2-(9$11)", 15.0),
        ("7*(12%5)+4!/(8&12)+(6@8)", 24.0),
        ("(5+5)*(2^3)-(6!/120)+(4$9)", 83.0),
        ("~10+25*(14@6)/(5^2)+3!-1", 5.0),
        ("((4!-(10$6))*2+(18&12))/3", 13.33333),
    ],
)
def test_conplicated_valid_expression(expression, expected_output):
    lexer = Lexer(expression)
    tokens = lexer.generate_tokens()
    parser = Parser(tokens)
    tree = parser.parse()
    interpreter = Interpreter()
    result = interpreter.visit(tree)
    assert result.value == expected_output
