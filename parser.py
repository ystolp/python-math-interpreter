# The parser parses the tokens into nodes and builds a tree acording to the priority level of the operators
from nodes import *
from tokens import TokenType

# Maps groups of operators to their priority level
OPERATORS_TO_LEVEL = {
    1: [TokenType.PLUS, TokenType.MINUS],
    2: [TokenType.MULTIPLY, TokenType.DIVIDE],
    3: [TokenType.POWER],
    4: [TokenType.MODULO],
    5: [TokenType.MAX, TokenType.MIN, TokenType.AVG],
    6: [TokenType.FACTORIAL, TokenType.SUM_DIGITS],  # Unary right operators
    7: [TokenType.NEGATION, TokenType.MINUS],  # Unary left operators
}


class Parser:
    def __init__(self, tokens):
        self.tokens = iter(tokens)
        self.advance()
        self.in_negation = False  # Flag to detect multiple tildas

    def raise_error(self):
        raise Exception("Invalid Syntax")

    def advance(self):
        try:
            self.current_token = next(self.tokens)
        except StopIteration:
            self.current_token = None

    def parse(self):
        if self.current_token is None:
            return None

        result = self.expr_level_1()

        if self.current_token is not None:
            self.raise_error()

        return result

    def expr_level_1(self):
        result = self.expr_level_2()

        while (
            self.current_token is not None
            and self.current_token.type in OPERATORS_TO_LEVEL[1]
        ):
            if self.current_token.type == TokenType.PLUS:
                self.advance()
                result = AddNode(result, self.expr_level_2())
            elif self.current_token.type == TokenType.MINUS:
                self.advance()
                result = SubstructNode(result, self.expr_level_2())

        return result

    def expr_level_2(self):
        result = self.expr_level_3()

        while (
            self.current_token is not None
            and self.current_token.type in OPERATORS_TO_LEVEL[2]
        ):
            if self.current_token.type == TokenType.MULTIPLY:
                self.advance()
                result = MultiplyNode(result, self.expr_level_3())
            elif self.current_token.type == TokenType.DIVIDE:
                self.advance()
                result = DivideNode(result, self.expr_level_3())

        return result

    def expr_level_3(self):
        result = self.expr_level_4()

        while (
            self.current_token is not None
            and self.current_token.type in OPERATORS_TO_LEVEL[3]
        ):
            if self.current_token.type == TokenType.POWER:
                self.advance()
                result = PowerNode(result, self.expr_level_4())

        return result

    def expr_level_4(self):
        result = self.expr_level_5()

        while (
            self.current_token is not None
            and self.current_token.type in OPERATORS_TO_LEVEL[4]
        ):
            if self.current_token.type == TokenType.MODULO:
                self.advance()
                result = ModuloNode(result, self.expr_level_5())

        return result

    def expr_level_5(self):
        result = self.postfix()

        while (
            self.current_token is not None
            and self.current_token.type in OPERATORS_TO_LEVEL[5]
        ):
            if self.current_token.type == TokenType.MAX:
                self.advance()
                result = MaxNode(result, self.postfix())
            elif self.current_token.type == TokenType.MIN:
                self.advance()
                result = MinNode(result, self.postfix())
            elif self.current_token.type == TokenType.AVG:
                self.advance()
                result = AVGNode(result, self.postfix())

        return result

    # Level 6 - for right unary operators
    def postfix(self):
        result = self.prefix()

        while (
            self.current_token is not None
            and self.current_token.type in OPERATORS_TO_LEVEL[6]
        ):
            if self.current_token.type == TokenType.FACTORIAL:
                self.advance()
                result = FactorialNode(result)
            elif self.current_token.type == TokenType.SUM_DIGITS:
                self.advance()
                result = SumDigitsNode(result)
        return result

    # Level 7 - for left unary operators
    def prefix(self):
        token = self.current_token
        if not token:
            self.raise_error()

        if token.type == TokenType.MINUS:
            self.advance()
            return MinusNode(self.prefix())

        # Syntax note: putting ~ after a number (like: 2~, 2~+3) is invalid syntax,
        # tilda does not support number on it's left side, only another operator (for now atleast).
        # This works: 2+~-3 (=5)
        if token.type == TokenType.NEGATION:
            if self.in_negation:
                self.raise_error()
            self.advance()
            # Setting the flag true when starting an expression with negation and false afterwards
            self.in_negation = True
            operand = self.prefix()
            self.in_negation = False
            return NegationNode(operand)

        return self.base()

    def base(self):
        token = self.current_token
        if not token:
            self.raise_error()

        if token.type == TokenType.LPAREN:
            self.advance()
            result = self.expr_level_1()

            if (
                self.current_token is None
                or self.current_token.type != TokenType.RPAREN
            ):
                self.raise_error()

            self.advance()
            return result

        if token.type == TokenType.NUMBER:
            self.advance()
            return NumberNode(token.value)

        self.raise_error()
