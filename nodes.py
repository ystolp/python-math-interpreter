# A file containing all the node kinds for the operator order tree
from dataclasses import dataclass


@dataclass
class NumberNode:
    value: float

    def __repr__(self) -> str:
        return f"{self.value}"


@dataclass
class AddNode:
    node_a: any
    node_b: any

    def __repr__(self) -> str:
        return f"({self.node_a}+{self.node_b})"


@dataclass
class SubstructNode:
    node_a: any
    node_b: any

    def __repr__(self) -> str:
        return f"({self.node_a}-{self.node_b})"


@dataclass
class MultiplyNode:
    node_a: any
    node_b: any

    def __repr__(self) -> str:
        return f"({self.node_a}*{self.node_b})"


@dataclass
class DivideNode:
    node_a: any
    node_b: any

    def __repr__(self) -> str:
        return f"({self.node_a}/{self.node_b})"


@dataclass
class PowerNode:
    node_a: any
    node_b: any

    def __repr__(self) -> str:
        return f"({self.node_a}^{self.node_b})"


@dataclass
class ModuloNode:
    node_a: any
    node_b: any

    def __repr__(self) -> str:
        return f"({self.node_a}%{self.node_b})"


@dataclass
class MaxNode:
    node_a: any
    node_b: any

    def __repr__(self) -> str:
        return f"({self.node_a}${self.node_b})"


@dataclass
class MinNode:
    node_a: any
    node_b: any

    def __repr__(self) -> str:
        return f"({self.node_a}&{self.node_b})"


@dataclass
class AVGNode:
    node_a: any
    node_b: any

    def __repr__(self) -> str:
        return f"({self.node_a}@{self.node_b})"


@dataclass
class NegationNode:
    node: any

    def __repr__(self) -> str:
        return f"(~{self.node})"


@dataclass
class FactorialNode:
    node: any

    def __repr__(self) -> str:
        return f"({self.node}!)"


@dataclass
class MinusNode:
    node: any

    def __repr__(self) -> str:
        return f"(-{self.node})"


@dataclass
class SumDigitsNode:
    node: any

    def __repr__(self) -> str:
        return f"sum({self.node})"
