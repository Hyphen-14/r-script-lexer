# AST Node Definitions
# Group 2 - LD07

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass


# Program and statements
@dataclass(frozen=True)
class Program:
    statements: list[object]


@dataclass(frozen=True)
class Assign:
    name: str
    value: object
    line: int = 0


@dataclass(frozen=True)
class PrintStmt:
    args: list[object]
    line: int = 0


@dataclass(frozen=True)
class CatStmt:
    args: list[object]
    line: int = 0


@dataclass(frozen=True)
class IfStmt:
    condition: object
    then_body: list[object]
    else_body: list[object]
    line: int = 0


@dataclass(frozen=True)
class WhileStmt:
    condition: object
    body: list[object]
    line: int = 0


# Expressions and literals
@dataclass(frozen=True)
class BinOp:
    op: str
    left: object
    right: object
    line: int = 0


@dataclass(frozen=True)
class UnaryOp:
    op: str
    operand: object
    line: int = 0


@dataclass(frozen=True)
class CompareOp:
    op: str
    left: object
    right: object
    line: int = 0


@dataclass(frozen=True)
class NumberLiteral:
    value: int | float
    line: int = 0


@dataclass(frozen=True)
class StringLiteral:
    value: str
    line: int = 0


@dataclass(frozen=True)
class BooleanLiteral:
    value: bool
    line: int = 0


@dataclass(frozen=True)
class VarRef:
    name: str
    line: int = 0


# Pretty print AST
def format_ast(node: object, indent: int = 0) -> str:
    pad = "  " * indent
    if is_dataclass(node):
        name = node.__class__.__name__
        parts = [f"{pad}{name}("]
        for f in fields(node):
            if f.name == "line":
                continue
            val = getattr(node, f.name)
            if isinstance(val, list):
                if not val:
                    parts.append(f"{pad}  {f.name}=[]")
                else:
                    parts.append(f"{pad}  {f.name}=[")
                    for item in val:
                        parts.append(format_ast(item, indent + 2))
                    parts.append(f"{pad}  ]")
            elif is_dataclass(val):
                parts.append(f"{pad}  {f.name}=")
                parts.append(format_ast(val, indent + 2))
            else:
                parts.append(f"{pad}  {f.name}={val!r}")
        parts.append(f"{pad})")
        return "\n".join(parts)
    return f"{pad}{node!r}"
