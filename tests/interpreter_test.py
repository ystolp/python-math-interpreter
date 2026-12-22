import pytest

from interpreter import Interpreter
from nodes import *
from values import Number


def test_numbers():
    value = Interpreter().visit(NumberNode(86))
    assert value == Number(86)


def test_add():
    value = Interpreter().visit(AddNode(NumberNode(100), NumberNode(10)))
    assert value == Number(110)


def test_sub():
    value = Interpreter().visit(SubstructNode(NumberNode(100), NumberNode(10)))
    assert value == Number(90)


def test_mul():
    value = Interpreter().visit(MultiplyNode(NumberNode(100), NumberNode(10)))
    assert value == Number(1000)


def test_div():
    value = Interpreter().visit(DivideNode(NumberNode(100), NumberNode(10)))
    assert value == Number(10)


def test_pow():
    value = Interpreter().visit(PowerNode(NumberNode(5), NumberNode(2)))
    assert value == Number(25)


def test_mod():
    value = Interpreter().visit(ModuloNode(NumberNode(10), NumberNode(3)))
    assert value == Number(1)


def test_max():
    value = Interpreter().visit(MaxNode(NumberNode(100), NumberNode(10)))
    assert value == Number(100)


def test_min():
    value = Interpreter().visit(MinNode(NumberNode(100), NumberNode(10)))
    assert value == Number(10)


def test_avg():
    value = Interpreter().visit(AVGNode(NumberNode(100), NumberNode(10)))
    assert value == Number(55)


def test_neg():
    value = Interpreter().visit(NegationNode(NumberNode(-10)))
    assert value == Number(10)


def test_minus():
    value = Interpreter().visit(MinusNode(NumberNode(10)))
    assert value == Number(-10)


def test_fac():
    value = Interpreter().visit(FactorialNode(NumberNode(3)))
    assert value == Number(6)


def test_sum_dig():
    value = Interpreter().visit(SumDigitsNode(NumberNode(123)))
    assert value == Number(6)


def test_negative_factorial_err():
    with pytest.raises(Exception) as excinfo:
        value = Interpreter().visit(FactorialNode(NumberNode(-3)))
    assert excinfo.value.args[0] == "Factorial error, factorial for negative number"


def test_float_factorial_err():
    with pytest.raises(Exception) as excinfo:
        value = Interpreter().visit(FactorialNode(NumberNode(8.6)))
    assert (
        excinfo.value.args[0] == "Factorial error, factorial for floating point number"
    )


def test_zero_division_err():
    with pytest.raises(Exception) as excinfo:
        value = Interpreter().visit(DivideNode(NumberNode(8.6), NumberNode(0)))
    assert excinfo.value.args[0] == "Division by zero error"


def test_negative_sum_dig_err():
    with pytest.raises(Exception) as excinfo:
        value = Interpreter().visit(SumDigitsNode(NumberNode(-123)))
    assert excinfo.value.args[0] == "SumDigits error, can't sum for negative number"
