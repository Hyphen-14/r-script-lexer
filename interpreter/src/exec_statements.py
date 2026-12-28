"""
=============================================================================
Compilation Technique (Class LD07) - Group Assignment Project 2
R-Like Interpreter — Statement Output Evaluator (Case 1)

Group : Group 2 — R-Like Scripting
PIC   : 2802438754 - Nathasa Bintang Kayesa
=============================================================================

PETUNJUK PENGERJAAN (EVALUATOR PRINT & CAT):
--------------------------------------------
Tugas modul ini adalah mengeksekusi node AST `PrintStmt` dan `CatStmt`
yang dihasilkan oleh `src/parser.py` (`src/ast_nodes.py`).

Yang perlu diimplementasikan:
1. Helper `format_value(val)` untuk mengubah nilai Python ke string rapi:
   - Jika `val` adalah `float` yang nilainya bulat (misal `20.0` dari `60 / 3`),
     tampilkan sebagai `"20"` (agar sesuai output Slide 20: `Average is 20`).
   - Jika `val` adalah `str`, decode escape sequence seperti `"\\n"` menjadi
     newline sungguhan `"\n"`, `"\\t"` menjadi tab `"\t"`.
2. Fungsi `exec_print(node: PrintStmt, eval_expr, env: dict, output_buf: list[str])`:
   - Evaluasi semua argumen di `node.args` menggunakan `eval_expr(arg, env)`.
   - Gabungkan dengan spasi, lalu tambahkan newline `"\n"` di akhir ke `output_buf`.
   - Contoh Slide 19: `print("Hello, world!")` -> `"Hello, world!\n"`.
3. Fungsi `exec_cat(node: CatStmt, eval_expr, env: dict, output_buf: list[str])`:
   - Evaluasi semua argumen di `node.args`.
   - Gabungkan nilainya ke `output_buf` (perhatikan spasi antar argumen agar
     `cat("num1 is ", num1, "\n")` menghasilkan `"num1 is 10\n"` tanpa spasi ganda,
     dan `cat(oddnum, " ")` menghasilkan `"1 "` / `"3 "` dst.).
   - `cat()` TIDAK otomatis menambah newline kecuali ada `"\n"` di argumennya.
=============================================================================
"""

from src.ast_nodes import CatStmt, PrintStmt  # noqa: F401

# TODO (Nathasa): Implementasikan `format_value`, `exec_print`, dan `exec_cat`.
