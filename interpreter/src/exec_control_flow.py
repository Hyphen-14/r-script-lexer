"""
=============================================================================
Compilation Technique (Class LD07) - Group Assignment Project 2
R-Like Interpreter — Control Flow Evaluator (Cases 3 & 4)

Group : Group 2 — R-Like Scripting
PIC   : 2802431395 - Samuel Tristan Ryansyah
=============================================================================

PETUNJUK PENGERJAAN (EVALUATOR PERBANDINGAN, IF/ELSE & WHILE):
--------------------------------------------------------------
Tugas modul ini adalah mengeksekusi operasi perbandingan serta struktur
kontrol `if / else` (Kasus 3) dan perulangan `while` (Kasus 4).

Yang perlu diimplementasikan:
1. Fungsi `eval_compare(node: CompareOp, eval_expr, env: dict) -> bool`:
   - Evaluasi `left = eval_expr(node.left, env)` dan `right = eval_expr(node.right, env)`.
   - Dukung 6 operator relasional: `==`, `!=`, `<`, `<=`, `>`, `>=`.
2. Fungsi `exec_if(node: IfStmt, eval_expr, exec_block, env: dict, output_buf: list[str])`:
   - Evaluasi `node.condition`.
   - Jika `True`, jalankan `exec_block(node.then_body, env, output_buf)`.
   - Jika `False` dan `node.else_body` tidak kosong, jalankan `exec_block(node.else_body, env, output_buf)`.
3. Fungsi `exec_while(node: WhileStmt, eval_expr, exec_block, env: dict, output_buf: list[str], max_iter: int = 100000)`:
   - Selama `bool(eval_expr(node.condition, env))` bernilai `True`:
     * Jalankan `exec_block(node.body, env, output_buf)`.
     * Hitung jumlah iterasi; jika melebihi `max_iter`, raise `RuntimeError`
       untuk mencegah infinite loop (penting agar Streamlit app tidak hang!).
=============================================================================
"""

from __future__ import annotations

import operator
from typing import Any, Callable

from src.ast_nodes import CompareOp, IfStmt, WhileStmt

EvalExprFn = Callable[[Any, dict[str, Any]], Any]
ExecBlockFn = Callable[[list[Any], dict[str, Any], list[str]], None]

_COMPARE_OPS: dict[str, Callable[[Any, Any], bool]] = {
    "==": operator.eq,
    "!=": operator.ne,
    "<": operator.lt,
    "<=": operator.le,
    ">": operator.gt,
    ">=": operator.ge,
}


def eval_compare(node: CompareOp, eval_expr: EvalExprFn, env: dict[str, Any]) -> bool:
    """Evaluate a relational comparison node (`==`, `!=`, `<`, `<=`, `>`, `>=`)."""
    op_fn = _COMPARE_OPS.get(node.op)
    if op_fn is None:
        raise ValueError(f"Unsupported comparison operator '{node.op}' at line {node.line}")

    left = eval_expr(node.left, env)
    right = eval_expr(node.right, env)
    try:
        return bool(op_fn(left, right))
    except TypeError as exc:
        raise TypeError(
            f"Cannot compare {type(left).__name__} and {type(right).__name__} "
            f"with '{node.op}' at line {node.line}"
        ) from exc


def exec_if(
    node: IfStmt,
    eval_expr: EvalExprFn,
    exec_block: ExecBlockFn,
    env: dict[str, Any],
    output_buf: list[str],
) -> None:
    """Execute an `if / else` (or `else if`) conditional statement node."""
    if bool(eval_expr(node.condition, env)):
        exec_block(node.then_body, env, output_buf)
    elif node.else_body:
        exec_block(node.else_body, env, output_buf)


def exec_while(
    node: WhileStmt,
    eval_expr: EvalExprFn,
    exec_block: ExecBlockFn,
    env: dict[str, Any],
    output_buf: list[str],
    max_iter: int = 100000,
) -> None:
    """Execute a `while` loop node with an iteration limit to guard against infinite loops."""
    iterations = 0
    while bool(eval_expr(node.condition, env)):
        iterations += 1
        if iterations > max_iter:
            raise RuntimeError(
                f"Infinite loop detected (exceeded max_iter={max_iter}) at line {node.line}"
            )
        exec_block(node.body, env, output_buf)
