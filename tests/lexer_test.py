import pytest

from lexer import Lexer
from tokens import Token, TokenType


def test_empty():
    tokens = list(Lexer("").generate_tokens())
    assert tokens == []


def test_spaces():
    tokens = list(Lexer("   \t \n\t\t ").generate_tokens())
    assert tokens == []


@pytest.mark.parametrize(
    "num,expected",
    [
        ("123", [Token(TokenType.NUMBER, 123.000)]),
        ("123.456", [Token(TokenType.NUMBER, 123.456)]),
        ("123.", [Token(TokenType.NUMBER, 123.000)]),
        (".456", [Token(TokenType.NUMBER, 000.456)]),
        (".", [Token(TokenType.NUMBER, 000.000)]),
    ],
)
def test_numbers(num, expected):
    tokens = list(Lexer(num).generate_tokens())
    assert tokens == expected


@pytest.mark.parametrize(
    "operator,expected_token",
    [
        ("+", [Token(TokenType.PLUS)]),
        ("-", [Token(TokenType.MINUS)]),
        ("*", [Token(TokenType.MULTIPLY)]),
        ("/", [Token(TokenType.DIVIDE)]),
        ("%", [Token(TokenType.MODULO)]),
        ("$", [Token(TokenType.MAX)]),
        ("&", [Token(TokenType.MIN)]),
        ("@", [Token(TokenType.AVG)]),
        ("~", [Token(TokenType.NEGATION)]),
        ("!", [Token(TokenType.FACTORIAL)]),
        ("#", [Token(TokenType.SUM_DIGITS)]),
    ],
)
def test_operators(operator, expected_token):
    tokens = list(Lexer(operator).generate_tokens())
    assert tokens == expected_token


def test_parens():
    tokens = list(Lexer("()").generate_tokens())
    assert tokens == [Token(TokenType.LPAREN), Token(TokenType.RPAREN)]


def test_illegal_character_error():
    with pytest.raises(Exception) as excinfo:
        tokens = list(Lexer("(I love testing)").generate_tokens())
    assert excinfo.value.args[0] == "Illegal Character 'I'"
