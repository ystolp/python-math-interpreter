# The interpreter reads the tree from the parser and executes the corresponding functions
from nodes import *
from values import Number

PRECISION = (
    5  # Max digits after floating point, to partially bypass pythons float inaccuracy
)


class Interpreter:
    def visit(self, node):
        method_name = f"visit_{type(node).__name__}"
        method = getattr(self, method_name)
        return method(node)

    def visit_NumberNode(self, node):
        return Number(round(node.value, PRECISION))

    def visit_AddNode(self, node):
        return Number(
            round(
                self.visit(node.node_a).value + self.visit(node.node_b).value, PRECISION
            )
        )

    def visit_SubstructNode(self, node):
        return Number(
            round(
                self.visit(node.node_a).value - self.visit(node.node_b).value, PRECISION
            )
        )

    def visit_MultiplyNode(self, node):
        return Number(
            round(
                self.visit(node.node_a).value * self.visit(node.node_b).value, PRECISION
            )
        )

    def visit_DivideNode(self, node):
        try:
            return Number(
                round(
                    self.visit(node.node_a).value / self.visit(node.node_b).value,
                    PRECISION,
                )
            )
        except ZeroDivisionError:
            raise Exception("Division by zero error")

    def visit_PowerNode(self, node):
        return Number(
            round(
                self.visit(node.node_a).value ** self.visit(node.node_b).value,
                PRECISION,
            )
        )

    def visit_ModuloNode(self, node):
        return Number(
            round(
                self.visit(node.node_a).value % self.visit(node.node_b).value, PRECISION
            )
        )

    def visit_MaxNode(self, node):
        res1 = self.visit(node.node_a).value
        res2 = self.visit(node.node_b).value
        return Number(round((max(res2, res1)), PRECISION))

    def visit_MinNode(self, node):
        res1 = self.visit(node.node_a).value
        res2 = self.visit(node.node_b).value
        return Number(round((min(res2, res1)), PRECISION))

    def visit_AVGNode(self, node):
        res1 = self.visit(node.node_a).value
        res2 = self.visit(node.node_b).value
        return Number(round((res1 + res2) / 2, PRECISION))

    def visit_NegationNode(self, node):
        return Number(round(-self.visit(node.node).value, PRECISION))

    def visit_MinusNode(self, node):
        return Number(round(-self.visit(node.node).value, PRECISION))

    def visit_FactorialNode(self, node):
        res = round(self.visit(node.node).value, PRECISION)
        factorial = 1
        if res == 0:
            factorial = 1
        elif res < 0:
            raise Exception("Factorial error, factorial for negative number")
        elif res != int(res):
            raise Exception("Factorial error, factorial for floating point number")
        else:
            for i in range(1, int(res) + 1):
                factorial *= i
        return Number(factorial)

    def visit_SumDigitsNode(self, node):
        def sum_digits(num: int | float) -> int:
            sum = 0
            if num < 0:
                return 0
            for i in str(num):
                if i == ".":
                    continue
                sum += int(i)
            return sum

        res = round(self.visit(node.node).value, PRECISION)
        if res < 0:
            raise Exception("SumDigits error, can't sum for negative number")
        else:
            sum = sum_digits(res)
        return Number(sum)
