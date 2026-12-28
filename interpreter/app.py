"""
=============================================================================
Compilation Technique (Class LD07) - Group Assignment Project 2
R-Like Interpreter — Streamlit Web Deployment (Score Max 100)

Group : Group 2 — R-Like Scripting
PIC   : 2802515261 - Early Achiril Putra
=============================================================================

PETUNJUK PENGERJAAN (STREAMLIT WEB APP — SCORE MAX 100):
--------------------------------------------------------
Sesuai Slide 3 & 4, deployment interpreter ke Web (Streamlit) bernilai
Score Max 100! Jalankan lokal dengan:
    streamlit run app.py

Fitur yang disarankan di `app.py`:
1. Header & identitas Group 2 (R-Like Scripting — Compilation Technique LD07).
2. Sidebar / Dropdown untuk memilih langsung 4 file kasus uji dari `sample_inputs/`:
   - `hello.r` (Case 1: Simple Statement)
   - `SumAndAverage.r` (Case 2: Simple Arithmetic Expression)
   - `BigNumber.r` (Case 3: Simple Conditional IF with Block)
   - `ListOddNumber.r` (Case 4: Simple Looping with Conditional IF Block)
   serta fitur upload file `.r` kustom.
3. Layout 2 kolom (Side-by-Side):
   - Kiri: Text area editor kode R-Like + tombol **Run Interpreter**.
   - Kanan: Tabs berisi:
     * **Console Output**: hasil eksekusi dari `run_r_code(source)` (`rscript.py`)
     * **Variables (Symbol Table)**: isi dictionary `env` setelah eksekusi
     * **Syntax Tree (AST)**: hasil `format_ast(tree)` dari `src/parser.py`
     * **Tokens (Lexer)**: tabel token dari `tokenize_code(source)` (`src/lexer.py`)
4. Tombol Download hasil kode `.r` atau output eksekusi.
5. (Opsional Bonus) Deploy gratis ke https://share.streamlit.io dari repo GitHub!
=============================================================================
"""

import streamlit as st  # noqa: F401

# TODO (Early): Bangun aplikasi web Streamlit interaktif menggunakan `rscript.run_r_code`,
# `src.parser.parse_code`, dan `src.lexer.tokenize_code`.
