# A file containing defining the token types and the token class

from dataclasses import dataclass
from enum import Enum


class TokenType(Enum):
    NUMBER = 0      # any number
    PLUS = 1        # +
    MINUS = 2       # -
    MULTIPLY = 3    # *
    DIVIDE = 4      # /
    LPAREN = 5      # (
    RPAREN = 6      # )
    POWER = 7       # ^
    MODULO = 8      # %
    MAX = 9         # $
    MIN = 10        # &
    AVG = 11        # @
    NEGATION = 12   # ~
    FACTORIAL = 13  # !
    SUM_DIGITS = 14 # #


@dataclass
class Token:
    type: TokenType
    value: any = None

    def __repr__(self) -> str:
        return self.type.name + (f":{self.value}" if self.value is not None else "")
