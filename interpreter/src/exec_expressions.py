# R-Like Expression & Assignment Evaluator (Case 2)
# Group 2 - LD07
# PIC: 2802521932 - Athallah Rafif Rijal Belvana

from __future__ import annotations

from src.ast_nodes import (
    Assign,
    BinOp,
    BooleanLiteral,
    CompareOp,
    NumberLiteral,
    StringLiteral,
    UnaryOp,
    VarRef,
)


# Assignment: name <- value
def exec_assign(node: Assign, eval_expr, env: dict) -> None:
    env[node.name] = eval_expr(node.value, env)


# Like R, arithmetic accepts numbers and booleans (TRUE = 1, FALSE = 0) only.
# Without this check Python would allow "a" + "b" and "a" * 3.
def _require_numeric(value: object, op: str, line: int) -> None:
    if not isinstance(value, (int, float)):
        raise TypeError(f"Non-numeric argument to operator '{op}' at line {line}")


def _eval_binop(node: BinOp, left: object, right: object) -> int | float:
    _require_numeric(left, node.op, node.line)
    _require_numeric(right, node.op, node.line)

    if node.op in ("/", "%%") and right == 0:
        kind = "Division" if node.op == "/" else "Modulo"
        raise ZeroDivisionError(f"{kind} by zero at line {node.line}")

    if node.op == "+":
        return left + right
    if node.op == "-":
        return left - right
    if node.op == "*":
        return left * right
    if node.op == "/":
        return left / right
    if node.op == "%%":
        # Python and R agree here: the result takes the sign of the divisor.
        return left % right
    raise ValueError(f"Unknown operator '{node.op}' at line {node.line}")


# Expression evaluator; eval_compare is called as eval_compare(node, env)
def eval_expression(node: object, env: dict, eval_compare=None) -> object:
    if isinstance(node, (NumberLiteral, StringLiteral, BooleanLiteral)):
        return node.value

    if isinstance(node, VarRef):
        if node.name not in env:
            raise NameError(f"Undefined variable '{node.name}' at line {node.line}")
        return env[node.name]

    if isinstance(node, UnaryOp):
        operand = eval_expression(node.operand, env, eval_compare)
        _require_numeric(operand, node.op, node.line)
        if node.op == "-":
            return -operand
        raise ValueError(f"Unknown unary operator '{node.op}' at line {node.line}")

    if isinstance(node, BinOp):
        left = eval_expression(node.left, env, eval_compare)
        right = eval_expression(node.right, env, eval_compare)
        return _eval_binop(node, left, right)

    if isinstance(node, CompareOp):
        if eval_compare is None:
            raise NotImplementedError(
                f"Comparison '{node.op}' at line {node.line} needs an eval_compare function"
            )
        return eval_compare(node, env)

    raise TypeError(f"Unknown expression node: {type(node).__name__}")
