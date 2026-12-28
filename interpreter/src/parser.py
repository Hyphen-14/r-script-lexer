# R-Like Syntax Analyzer (PLY Yacc)
# Group 2 - LD07

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import sys
import ply.yacc as yacc

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.ast_nodes import (
    Assign,
    BinOp,
    BooleanLiteral,
    CatStmt,
    CompareOp,
    IfStmt,
    NumberLiteral,
    PrintStmt,
    Program,
    StringLiteral,
    UnaryOp,
    VarRef,
    WhileStmt,
    format_ast,
)
from src.lexer import LexerErrorRecord, build_lexer, find_column, tokens  # noqa: F401


# Syntax error record
@dataclass(frozen=True)
class SyntaxErrorRecord:
    line: int
    column: int
    message: str


# Operator precedence
precedence = (
    ("nonassoc", "EQ", "NE", "LT", "LE", "GT", "GE"),
    ("left", "PLUS", "MINUS"),
    ("left", "TIMES", "DIVIDE", "MODULO"),
    ("right", "UMINUS"),
)

_syntax_errors: list[SyntaxErrorRecord] = []


# Program and statements
def p_program(p):
    "program : stmt_list"
    p[0] = Program(statements=p[1])


def p_stmt_list_append(p):
    "stmt_list : stmt_list stmt"
    p[0] = p[1] + [p[2]]


def p_stmt_list_empty(p):
    "stmt_list : empty"
    p[0] = []


def p_stmt_simple(p):
    """stmt : assign_stmt opt_semi
            | print_stmt opt_semi
            | cat_stmt opt_semi"""
    p[0] = p[1]


def p_stmt_compound(p):
    """stmt : if_stmt
            | while_stmt"""
    p[0] = p[1]


def p_opt_semi(p):
    """opt_semi : SEMICOLON
                | empty"""
    p[0] = None


# Assignment and output rules
def p_assign_stmt(p):
    "assign_stmt : ID ASSIGN expr"
    p[0] = Assign(name=p[1], value=p[3], line=p.lineno(1))


def p_print_stmt(p):
    "print_stmt : PRINT LPAREN arg_list RPAREN"
    p[0] = PrintStmt(args=p[3], line=p.lineno(1))


def p_cat_stmt(p):
    "cat_stmt : CAT LPAREN arg_list RPAREN"
    p[0] = CatStmt(args=p[3], line=p.lineno(1))


def p_arg_list(p):
    """arg_list : arg_items
                | empty"""
    p[0] = p[1] if p[1] is not None else []


def p_arg_items_multi(p):
    "arg_items : arg_items COMMA expr"
    p[0] = p[1] + [p[3]]


def p_arg_items_single(p):
    "arg_items : expr"
    p[0] = [p[1]]


# Control flow rules
def p_block(p):
    "block : LBRACE stmt_list RBRACE"
    p[0] = p[2]


def p_if_stmt(p):
    "if_stmt : IF LPAREN expr RPAREN block"
    p[0] = IfStmt(condition=p[3], then_body=p[5], else_body=[], line=p.lineno(1))


def p_if_else_stmt(p):
    "if_stmt : IF LPAREN expr RPAREN block ELSE block"
    p[0] = IfStmt(condition=p[3], then_body=p[5], else_body=p[7], line=p.lineno(1))


def p_if_elseif_stmt(p):
    "if_stmt : IF LPAREN expr RPAREN block ELSE if_stmt"
    p[0] = IfStmt(condition=p[3], then_body=p[5], else_body=[p[7]], line=p.lineno(1))


def p_while_stmt(p):
    "while_stmt : WHILE LPAREN expr RPAREN block"
    p[0] = WhileStmt(condition=p[3], body=p[5], line=p.lineno(1))


# Expression rules
def p_expr_binop(p):
    """expr : expr PLUS expr
            | expr MINUS expr
            | expr TIMES expr
            | expr DIVIDE expr
            | expr MODULO expr"""
    p[0] = BinOp(op=p[2], left=p[1], right=p[3], line=p.lineno(2))


def p_expr_compare(p):
    """expr : expr EQ expr
            | expr NE expr
            | expr LT expr
            | expr LE expr
            | expr GT expr
            | expr GE expr"""
    p[0] = CompareOp(op=p[2], left=p[1], right=p[3], line=p.lineno(2))


def p_expr_uminus(p):
    "expr : MINUS expr %prec UMINUS"
    p[0] = UnaryOp(op="-", operand=p[2], line=p.lineno(1))


def p_expr_group(p):
    "expr : LPAREN expr RPAREN"
    p[0] = p[2]


def p_expr_number(p):
    "expr : NUMBER"
    p[0] = NumberLiteral(value=p[1], line=p.lineno(1))


def p_expr_string(p):
    "expr : STRING"
    p[0] = StringLiteral(value=p[1], line=p.lineno(1))


def p_expr_boolean(p):
    "expr : BOOLEAN"
    p[0] = BooleanLiteral(value=(p[1] == "TRUE"), line=p.lineno(1))


def p_expr_id(p):
    "expr : ID"
    p[0] = VarRef(name=p[1], line=p.lineno(1))


def p_empty(p):
    "empty :"
    p[0] = None


# Syntax error handler
def p_error(p):
    if p is None:
        _syntax_errors.append(
            SyntaxErrorRecord(line=0, column=0, message="Unexpected end of input")
        )
    else:
        col = find_column(p.lexer.lexdata, p.lexpos)
        _syntax_errors.append(
            SyntaxErrorRecord(
                line=p.lineno,
                column=col,
                message=f"Unexpected token {p.type} ({p.value!r})",
            )
        )


# Parser builder and runner
def build_parser():
    return yacc.yacc(debug=False, write_tables=False)


def parse_code(
    source_code: str,
) -> tuple[Program | None, list[LexerErrorRecord], list[SyntaxErrorRecord]]:
    _syntax_errors.clear()
    lexer = build_lexer()
    parser = build_parser()
    ast_tree = parser.parse(source_code, lexer=lexer)
    return ast_tree, list(lexer.errors), list(_syntax_errors)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    arg_parser = argparse.ArgumentParser(description="R-Like Syntax Analyzer (PLY Yacc)")
    arg_parser.add_argument("--file", type=Path, required=True, help="Path ke file .r")
    args = arg_parser.parse_args()

    source = args.file.read_text(encoding="utf-8")
    tree, lex_errors, syn_errors = parse_code(source)

    print("=" * 70)
    print(f" Syntax Analysis: {args.file.name}")
    print("=" * 70)
    if lex_errors:
        print("Lexical Errors:")
        for err in lex_errors:
            print(f"  - Line {err.line}, Col {err.column}: Illegal character {err.character!r}")
    if syn_errors:
        print("Syntax Errors:")
        for err in syn_errors:
            print(f"  - Line {err.line}, Col {err.column}: {err.message}")
    if tree is not None and not lex_errors and not syn_errors:
        print(format_ast(tree))
        print("-" * 70)
        print(f"Status: VALID SYNTAX ({len(tree.statements)} top-level statements)")
        print("=" * 70)
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
