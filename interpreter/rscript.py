"""
=============================================================================
Compilation Technique (Class LD07) - Group Assignment Project 2
R-Like Interpreter — Console Mode CLI Runner (Score Max 90)

Group : Group 2 — R-Like Scripting
PIC   : 2802521932 - Athallah Rafif Rijal Belvana
=============================================================================

PETUNJUK PENGERJAAN (CONSOLE MODE INTERPRETER):
-----------------------------------------------
Sesuai Slide 19–22, program harus bisa dijalankan dari command prompt seperti:
    python rscript.py sample_inputs/hello.r
    python rscript.py sample_inputs/SumAndAverage.r
    python rscript.py sample_inputs/BigNumber.r
    python rscript.py sample_inputs/ListOddNumber.r

Langkah implementasi:
1. Buat fungsi `run_r_code(source_code: str) -> tuple[str, dict, list[str]]`:
   - Panggil `parse_code(source_code)` dari `src/parser.py`.
   - Jika ada `lex_errors` atau `syn_errors`, kembalikan daftar pesan error.
   - Jika valid, buat `env = {}` dan `output_buf = []`.
   - Buat dispatcher `exec_block(stmts, env, output_buf)` yang memanggil:
     * `exec_assign` (`src/exec_expressions.py`) untuk `Assign`
     * `exec_print` / `exec_cat` (`src/exec_statements.py`) untuk `PrintStmt` / `CatStmt`
     * `exec_if` / `exec_while` (`src/exec_control_flow.py`) untuk `IfStmt` / `WhileStmt`
   - Kembalikan `("".join(output_buf), env, errors)` agar fungsi ini juga bisa
     langsung dipakai oleh `app.py` (Streamlit) dan `tests/test_interpreter.py`!
2. Di `main()`, baca argumen nama file `.r` (via `sys.argv` / `argparse`),
   panggil `run_r_code(...)`, lalu cetak output ke terminal.
=============================================================================
"""

from src.parser import parse_code  # noqa: F401

# TODO (Athallah): Implementasikan `run_r_code` dan CLI `main()` untuk Console Mode.
