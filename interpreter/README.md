# Project 2 — R-Like Syntax Analyzer & Interpreter (Python PLY + Streamlit)

**Group 2 — R-Like Scripting** | Compilation Technique (Class LD07) — BINUS University  
Dosen Pengampu: **Dr. (Cand) Johannes Simatupang, S.Kom., M.Kom., COBIT5, CITAP**  
Batas Pengumpulan: **10 Januari 2027** (`johannes.simatupang@binus.ac.id`) | Video Presentasi: **Max 8 Menit**

---

## Target Rubrik Penilaian (Slide 3 & Slide 4)
- **Parser saja**: Max 75
- **Interpreter Console Mode (`python rscript.py <file.r>`)**: **Max 90**
- **Deployment Interpreter ke Web (Streamlit `app.py`)**: **Max 100**

---

## 4 Kasus Uji & Expected Console Output (Slide 19–22)

1. **`sample_inputs/hello.r`** →
   ```text
   Hello, world!
   Thanks
   ```
2. **`sample_inputs/SumAndAverage.r`** →
   ```text
   num1 is 10
   num2 is 20
   num3 is 30
   Sum 3 numbers is 60
   Average is 20
   ```
3. **`sample_inputs/BigNumber.r`** →
   ```text
   Big Number is 20
   ```
4. **`sample_inputs/ListOddNumber.r`** →
   ```text
   List of Odd Number 1-100: 
   1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31 33 35 37 39 41 43 45 47 49 51 53 55 57 59 61 63 65 67 69 71 73 75 77 79 81 83 85 87 89 91 93 95 97 99 
   ```

---

## Pembagian Tugas Kolaboratif (Flat Teamwork)

| Anggota (NIM) | File yang Dikerjakan | Status |
|---|---|---|
| **Yasin Taryaqil Aghyar** (`2802495051`) | `src/lexer.py`, `src/ast_nodes.py`, `src/parser.py` (PLY Lex & Yacc Syntax Analyzer) | **Selesai** |
| **Nathasa Bintang Kayesa** (`2802438754`) | `src/exec_statements.py` (`print` & `cat` — Kasus 1) & `docs/LAPORAN_PROJECT2.md` | Template siap diisi |
| **Athallah Rafif Rijal Belvana** (`2802521932`) | `src/exec_expressions.py` (`<-`, `+ - * / %%` — Kasus 2) & `rscript.py` (Console CLI — Max 90) | Template siap diisi |
| **Samuel Tristan Ryansyah** (`2802431395`) | `src/exec_control_flow.py` (`if/else`, `while`, perbandingan — Kasus 3 & 4) & Video Presentasi (Max 8m) | Template siap diisi |
| **Early Achiril Putra** (`2802515261`) | `app.py` (**Streamlit Web UI — Max 100**) & `tests/test_interpreter.py` | Template siap diisi |

---

## Cara Menguji Parser (Bagian Yasin)
Jalankan dari folder `interpreter/`:
```bash
python src/parser.py --file sample_inputs/hello.r
python src/parser.py --file sample_inputs/SumAndAverage.r
python src/parser.py --file sample_inputs/BigNumber.r
python src/parser.py --file sample_inputs/ListOddNumber.r
```
