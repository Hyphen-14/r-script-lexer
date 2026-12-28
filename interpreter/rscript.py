# R-Like Interpreter - Console Mode CLI
# Group 2 - LD07
# PIC: 2802521932 - Athallah Rafif Rijal Belvana
#
# Usage: python rscript.py sample_inputs/hello.r

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from src import exec_control_flow, exec_statements
from src.ast_nodes import Assign, CatStmt, IfStmt, PrintStmt, WhileStmt
from src.exec_expressions import eval_expression, exec_assign
from src.parser import parse_code


# Look up an evaluator when it is needed, so a missing one is reported clearly
# and programs that do not use it still run.
def _evaluator(module, name: str):
    func = getattr(module, name, None)
    if func is None:
        raise NotImplementedError(f"'{name}' is not implemented yet in {module.__name__}")
    return func


# Expression evaluation, with comparisons delegated to exec_control_flow
def _compare(node, env: dict) -> bool:
    return _evaluator(exec_control_flow, "eval_compare")(node, eval_expr, env)


def eval_expr(node, env: dict) -> object:
    return eval_expression(node, env, _compare)


# Statement dispatcher
def exec_block(stmts: list, env: dict, output_buf: list[str]) -> None:
    for stmt in stmts:
        if isinstance(stmt, Assign):
            exec_assign(stmt, eval_expr, env)
        elif isinstance(stmt, PrintStmt):
            _evaluator(exec_statements, "exec_print")(stmt, eval_expr, env, output_buf)
        elif isinstance(stmt, CatStmt):
            _evaluator(exec_statements, "exec_cat")(stmt, eval_expr, env, output_buf)
        elif isinstance(stmt, IfStmt):
            _evaluator(exec_control_flow, "exec_if")(
                stmt, eval_expr, exec_block, env, output_buf
            )
        elif isinstance(stmt, WhileStmt):
            _evaluator(exec_control_flow, "exec_while")(
                stmt, eval_expr, exec_block, env, output_buf
            )
        else:
            raise TypeError(f"Unknown statement node: {type(stmt).__name__}")


# Run source code and return (output, variables, errors).
# On a runtime error, output and variables produced so far are kept.
def run_r_code(source_code: str) -> tuple[str, dict, list[str]]:
    tree, lex_errors, syn_errors = parse_code(source_code)

    errors = [
        f"Lexical Error: Line {err.line}, Col {err.column}: "
        f"Illegal character {err.character!r}"
        for err in lex_errors
    ]
    for err in syn_errors:
        # The parser uses line 0 when the input ends too early.
        position = f"Line {err.line}, Col {err.column}: " if err.line else ""
        errors.append(f"Syntax Error: {position}{err.message}")
    if errors or tree is None:
        return "", {}, errors or ["Syntax Error: Unable to parse program"]

    env: dict = {}
    output_buf: list[str] = []
    try:
        exec_block(tree.statements, env, output_buf)
    except (NameError, TypeError, ValueError, ArithmeticError, RuntimeError) as exc:
        errors.append(f"Runtime Error: {type(exc).__name__}: {exc}")
    return "".join(output_buf), env, errors


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    arg_parser = argparse.ArgumentParser(description="R-Like Interpreter (Console Mode)")
    arg_parser.add_argument("file", type=Path, help="Path ke file .r")
    args = arg_parser.parse_args()

    try:
        # utf-8-sig also accepts files saved with a BOM by Windows editors.
        source = args.file.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"Cannot read file '{args.file}': {exc}", file=sys.stderr)
        return 1

    output, _, errors = run_r_code(source)
    sys.stdout.write(output)
    sys.stdout.flush()
    if errors and output and not output.endswith("\n"):
        print(file=sys.stderr)
    for message in errors:
        print(message, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
