# LAPORAN PROYEK 2: SYNTAX ANALYZER & INTERPRETER DEVELOPMENT (R-LIKE SCRIPTING)

**Mata Kuliah**: Compilation Technique (Kelas LD07)  
**Dosen Pengampu**: Dr. (Cand) Johannes Simatupang, S.Kom., M.Kom., COBIT5, CITAP  
**Kelompok**: Group 2 — R-Like Scripting  
**Institusi**: BINUS University  
**Batas Pengumpulan**: 10 Januari 2027 (`johannes.simatupang@binus.ac.id`)  
**Repository GitHub**: `https://github.com/Hyphen-14/r-script-lexer`

---

## 1. Identitas Anggota Kelompok & Pembagian Tugas Kolaboratif

| No | NIM | Nama Lengkap | Fokus Kontribusi Project 2 |
|---|---|---|---|
| 1 | `2802495051` | **Yasin Taryaqil Aghyar** | Restrukturisasi Repo, Core Lexer (`src/lexer.py`), AST (`src/ast_nodes.py`) & PLY Yacc Parser (`src/parser.py`) |
| 2 | `2802438754` | **Nathasa Bintang Kayesa** | Evaluator Statement Output (`src/exec_statements.py`) & Penyusunan Laporan PDF |
| 3 | `2802521932` | **Athallah Rafif Rijal Belvana** | Evaluator Ekspresi/Variabel (`src/exec_expressions.py`) & Console Mode CLI (`rscript.py`) |
| 4 | `2802431395` | **Samuel Tristan Ryansyah** | Evaluator Control Flow (`src/exec_control_flow.py`: `if/else`, `while`) & Video Presentasi (Max 8m) |
| 5 | `2802515261` | **Early Achiril Putra** | Streamlit Web App (`app.py` — Score Max 100) & Unit Tests (`tests/test_interpreter.py`) |

---

## 2. Arsitektur Syntax Analyzer & Interpreter (PLY Lex + Yacc + Streamlit)
*(Lengkapi ringkasan alur: Kode R-Like → `lexer.py` → `parser.py` (AST) → Evaluator (`exec_statements`, `exec_expressions`, `exec_control_flow`) → Output Console `rscript.py` & Web UI `app.py`).*

---

## 3. Hasil Pengujian 4 Kasus (Console Mode & Streamlit Web UI)
- **Kasus 1 (`hello.r`)**: *(Tempel screenshot output Console & Streamlit)*
- **Kasus 2 (`SumAndAverage.r`)**: *(Tempel screenshot output Console & Streamlit)*
- **Kasus 3 (`BigNumber.r`)**: *(Tempel screenshot output Console & Streamlit)*
- **Kasus 4 (`ListOddNumber.r`)**: *(Tempel screenshot output Console & Streamlit)*

---

## 4. Panduan Alur Presentasi Video (Maksimal 8 Menit)

Target durasi total **~7 menit 45 detik** (aman di bawah batas maksimal **8 menit**):

| Segmen | Durasi | Pembicara | Materi yang Disampaikan |
|---|---|---|---|
| **1. Pembukaan & PLY Yacc Parser** | `00:00 – 01:35` | **Yasin Taryaqil Aghyar** | Perkenalan Group 2, struktur repo baru (`lexical-analyzer/` & `interpreter/`), grammar PLY Yacc (`parser.py`), AST (`ast_nodes.py`), & demo parse AST. |
| **2. Evaluator Statement (Kasus 1)** | `01:35 – 03:05` | **Nathasa Bintang Kayesa** | Penjelasan `exec_statements.py` (`print`, `cat`, escape `\n`) & demo eksekusi `hello.r`. |
| **3. Evaluator Aritmatika & CLI (Kasus 2)** | `03:05 – 04:40` | **Athallah Rafif Rijal Belvana** | Penjelasan `exec_expressions.py` & `rscript.py` (Console Mode) serta demo `SumAndAverage.r`. |
| **4. Evaluator Control Flow (Kasus 3 & 4)** | `04:40 – 06:10` | **Samuel Tristan Ryansyah** | Penjelasan `exec_control_flow.py` (`if/else`, `while`, guard infinite loop) & demo `BigNumber.r` + `ListOddNumber.r`. |
| **5. Streamlit Web App, Testing & Penutup** | `06:10 – 07:45` | **Early Achiril Putra** | Demo live **Streamlit Web App (`app.py`)**, hasil `unittest`, & penutup bersama. |
