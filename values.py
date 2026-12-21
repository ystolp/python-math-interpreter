# A file containing the values the interpreter will return (for now only numbers)
from dataclasses import dataclass


@dataclass
class Number:
    value: float

    def __repr__(self) -> str:
        return str(self.value)
