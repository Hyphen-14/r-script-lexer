"""
=============================================================================
Compilation Technique (Class LD07) - Group Assignment Project 2
R-Like Interpreter — Expression & Assignment Evaluator (Case 2)

Group : Group 2 — R-Like Scripting
PIC   : 2802521932 - Athallah Rafif Rijal Belvana
=============================================================================

PETUNJUK PENGERJAAN (EVALUATOR VARIABEL & ARITMATIKA):
------------------------------------------------------
Tugas modul ini adalah mengevaluasi ekspresi dan assignment variabel dari AST
yang dihasilkan oleh `src/parser.py` (`src/ast_nodes.py`).

Yang perlu diimplementasikan:
1. Fungsi `exec_assign(node: Assign, eval_expr, env: dict)`:
   - Evaluasi `node.value` menggunakan `eval_expr(node.value, env)`.
   - Simpan hasilnya ke symbol table `env[node.name] = val`.
2. Fungsi `eval_expression(node, env: dict, eval_compare=None)`:
   - `NumberLiteral` -> kembalikan `node.value` (`int` atau `float`).
   - `StringLiteral` -> kembalikan `node.value` (`str`).
   - `BooleanLiteral` -> kembalikan `node.value` (`bool`).
   - `VarRef` -> cari `node.name` di `env`; jika belum didefinisikan, raise
     `NameError(f"Undefined variable '{node.name}' at line {node.line}")`.
   - `UnaryOp` (`-`) -> kembalikan `-operand`.
   - `BinOp`:
     * `+`  : penjumlahan (`left + right`)
     * `-`  : pengurangan (`left - right`)
     * `*`  : perkalian (`left * right`)
     * `/`  : pembagian (`left / right`, cek division by zero -> `ZeroDivisionError`)
     * `%%` : modulo R (`left % right`, cek division by zero -> `ZeroDivisionError`)
   - `CompareOp` -> delegasikan ke `eval_compare(node, env)` dari `exec_control_flow.py`.
=============================================================================
"""

from src.ast_nodes import (  # noqa: F401
    Assign,
    BinOp,
    BooleanLiteral,
    CompareOp,
    NumberLiteral,
    StringLiteral,
    UnaryOp,
    VarRef,
)

# TODO (Athallah): Implementasikan `exec_assign` dan `eval_expression`.
