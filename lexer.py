# The Lexer convertes the raw user input into iterable of tokens
from tokens import Token, TokenType

WHITESPACE = " \t\n"
DIGITS = "0123456789"

OPERATORS = "+-*/()^%$&@~!#"
CHAR_TO_TOKEN_TYPE = {
    "+": TokenType.PLUS,
    "-": TokenType.MINUS,
    "*": TokenType.MULTIPLY,
    "/": TokenType.DIVIDE,
    "(": TokenType.LPAREN,
    ")": TokenType.RPAREN,
    "^": TokenType.POWER,
    "%": TokenType.MODULO,
    "$": TokenType.MAX,
    "&": TokenType.MIN,
    "@": TokenType.AVG,
    "~": TokenType.NEGATION,
    "!": TokenType.FACTORIAL,
    "#": TokenType.SUM_DIGITS,
}


class Lexer:
    def __init__(self, text):
        self.text = iter(text)
        self.advance()

    def advance(self):
        try:
            self.current_char = next(self.text)
        except StopIteration:
            self.current_char = None

    def generate_tokens(self):
        while self.current_char is not None:
            if self.current_char in WHITESPACE:
                self.advance()
            elif self.current_char == "." or self.current_char in DIGITS:
                yield self.generate_number()
            elif self.current_char in OPERATORS:
                yield Token(CHAR_TO_TOKEN_TYPE[self.current_char])
                self.advance()
            else:
                raise Exception(f"Illegal Character '{self.current_char}'")

    def generate_number(self):
        decimal_point_count = 0
        number_str = self.current_char
        self.advance()

        while self.current_char is not None and (
            self.current_char == "." or self.current_char in DIGITS
        ):
            if self.current_char == ".":
                decimal_point_count += 1
                if decimal_point_count > 1:
                    break

            number_str += self.current_char
            self.advance()

        # If a number starts with '.' like: .123 it will be writen as 0.123
        if number_str.startswith("."):
            number_str = "0" + number_str
        # If a number ends with '.' like: 123. it will be writen as 123.0
        if number_str.endswith("."):
            number_str = "0" + number_str

        return Token(TokenType.NUMBER, float(number_str))
