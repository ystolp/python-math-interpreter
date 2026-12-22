from nodes import *
from parser import Parser
from tokens import Token, TokenType


def test_empty():
    tokens = []
    node = Parser(tokens).parse()
    assert node is None


def test_numbers():
    tokens = [Token(TokenType.NUMBER, 86.7)]
    node = Parser(tokens).parse()
    assert node == NumberNode(86.7)


def test_add():
    tokens = [
        Token(TokenType.NUMBER, 5),
        Token(TokenType.PLUS),
        Token(TokenType.NUMBER, 8),
    ]

    node = Parser(tokens).parse()
    assert node == AddNode(NumberNode(5), NumberNode(8))


def test_sub():
    tokens = [
        Token(TokenType.NUMBER, 5),
        Token(TokenType.MINUS),
        Token(TokenType.NUMBER, 8),
    ]

    node = Parser(tokens).parse()
    assert node == SubstructNode(NumberNode(5), NumberNode(8))


def test_mul():
    tokens = [
        Token(TokenType.NUMBER, 5),
        Token(TokenType.MULTIPLY),
        Token(TokenType.NUMBER, 8),
    ]

    node = Parser(tokens).parse()
    assert node == MultiplyNode(NumberNode(5), NumberNode(8))


def test_div():
    tokens = [
        Token(TokenType.NUMBER, 5),
        Token(TokenType.DIVIDE),
        Token(TokenType.NUMBER, 8),
    ]

    node = Parser(tokens).parse()
    assert node == DivideNode(NumberNode(5), NumberNode(8))


def test_pow():
    tokens = [
        Token(TokenType.NUMBER, 5),
        Token(TokenType.POWER),
        Token(TokenType.NUMBER, 8),
    ]

    node = Parser(tokens).parse()
    assert node == PowerNode(NumberNode(5), NumberNode(8))


def test_mod():
    tokens = [
        Token(TokenType.NUMBER, 5),
        Token(TokenType.MODULO),
        Token(TokenType.NUMBER, 8),
    ]

    node = Parser(tokens).parse()
    assert node == ModuloNode(NumberNode(5), NumberNode(8))


def test_max():
    tokens = [
        Token(TokenType.NUMBER, 5),
        Token(TokenType.MAX),
        Token(TokenType.NUMBER, 8),
    ]

    node = Parser(tokens).parse()
    assert node == MaxNode(NumberNode(5), NumberNode(8))


def test_min():
    tokens = [
        Token(TokenType.NUMBER, 5),
        Token(TokenType.MIN),
        Token(TokenType.NUMBER, 8),
    ]

    node = Parser(tokens).parse()
    assert node == MinNode(NumberNode(5), NumberNode(8))


def test_avg():
    tokens = [
        Token(TokenType.NUMBER, 5),
        Token(TokenType.AVG),
        Token(TokenType.NUMBER, 8),
    ]

    node = Parser(tokens).parse()
    assert node == AVGNode(NumberNode(5), NumberNode(8))


def test_neg():
    tokens = [
        Token(TokenType.NEGATION),
        Token(TokenType.NUMBER, 8),
    ]

    node = Parser(tokens).parse()
    assert node == NegationNode(NumberNode(8))


def test_fac():
    tokens = [
        Token(TokenType.NUMBER, 5),
        Token(TokenType.FACTORIAL),
    ]

    node = Parser(tokens).parse()
    assert node == FactorialNode(NumberNode(5))


def test_sum_dig():
    tokens = [
        Token(TokenType.NUMBER, 5),
        Token(TokenType.SUM_DIGITS),
    ]

    node = Parser(tokens).parse()
    assert node == SumDigitsNode(NumberNode(5))
