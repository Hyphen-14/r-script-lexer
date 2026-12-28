"""
=============================================================================
Compilation Technique (Class LD07) - Group Assignment Project 2
Automated Unit Tests for R-Like Syntax Analyzer & Interpreter

Group : Group 2 — R-Like Scripting
PIC   : 2802515261 - Early Achiril Putra
=============================================================================

PETUNJUK PENGERJAAN (UNIT TESTING PROJECT 2):
---------------------------------------------
Jalankan test dari folder `interpreter/` dengan perintah:
    python -m unittest discover -s tests -p "test_*.py" -v

Skenario pengujian yang disarankan:
1. Parser Tests (`parse_code` dari `src/parser.py`):
   - Pastikan keempat file di `sample_inputs/` (`hello.r`, `SumAndAverage.r`,
     `BigNumber.r`, `ListOddNumber.r`) menghasilkan AST valid dengan 0 lexical error
     dan 0 syntax error.
   - Uji input dengan syntax error (misal `if (num1 >) { }`) menghasilkan `syn_errors`.
2. Interpreter Output Tests (`run_r_code` dari `rscript.py`):
   - `hello.r` -> output mengandung `"Hello, world!"` dan `"Thanks"`.
   - `SumAndAverage.r` -> output mengandung `"Sum 3 numbers is 60"` dan `"Average is 20"`.
   - `BigNumber.r` -> output tepat `"Big Number is 20\n"`.
   - `ListOddNumber.r` -> output memuat header `"List of Odd Number 1-100:"` dan
     50 bilangan ganjil dari `1` sampai `99`.
3. Runtime Error Tests:
   - Variabel belum didefinisikan (`NameError`) dan pembagian nol (`ZeroDivisionError`).
=============================================================================
"""

import unittest  # noqa: F401
from src.parser import parse_code  # noqa: F401

# TODO (Early): Implementasikan class `TestRLikeInterpreter(unittest.TestCase)`.
