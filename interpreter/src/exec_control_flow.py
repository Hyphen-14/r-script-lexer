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

from src.ast_nodes import CompareOp, IfStmt, WhileStmt  # noqa: F401

# TODO (Samuel): Implementasikan `eval_compare`, `exec_if`, dan `exec_while`.
