# R-Like Scripting Compiler Suite (Lexical Analyzer & Interpreter)

Repositori kolaborasi **Group 2 — R-Like Scripting** untuk mata kuliah **Compilation Technique (Kelas LD07)**, BINUS University.  
Dosen Pengampu: **Dr. (Cand) Johannes Simatupang, S.Kom., M.Kom., COBIT5, CITAP**

Repositori ini dibagi menjadi **dua folder besar** yang masing-masing mewakili satu proyek:

| Folder Proyek | Judul Proyek | Teknologi Utama | Status |
|---|---|---|---|
| [`lexical-analyzer/`](lexical-analyzer/) | **Project 1 — Lexical Analyzer (Scanner)** | Python PLY (`ply.lex`) | **Selesai** |
| [`interpreter/`](interpreter/) | **Project 2 — Syntax Analyzer & Interpreter** | Python PLY (`ply.lex` + `ply.yacc`) + **Streamlit** | **Aktif (Deadline: 10 Jan 2027)** |

---

## Anggota Kelompok (Group 2 — Flat Teamwork Tanpa Hierarki)

1. `2802495051` — **Yasin Taryaqil Aghyar**
2. `2802438754` — **Nathasa Bintang Kayesa**
3. `2802521932` — **Athallah Rafif Rijal Belvana**
4. `2802431395` — **Samuel Tristan Ryansyah**
5. `2802515261` — **Early Achiril Putra**

---

## Struktur Repositori

```text
r-script-lexer/
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt                # ply>=3.11, streamlit>=1.40.0
├── lexical-analyzer/               # PROJECT 1: Lexical Analyzer (Selesai)
│   ├── run_all.py
│   ├── src/                        # r_lexer.py & case1..case4
│   ├── sample_inputs/              # case1_input.R .. case4_input.R
│   ├── tests/                      # test_r_lexer.py
│   └── docs/                       # Laporan & script presentasi Project 1
└── interpreter/                    # PROJECT 2: Syntax Analyzer & Interpreter (Aktif)
    ├── README.md                   # Panduan detail Project 2 & pembagian tugas
    ├── rscript.py                  # [Athallah] Console Mode CLI (Score Max 90)
    ├── app.py                      # [Early] Streamlit Web App (Score Max 100)
    ├── src/
    │   ├── __init__.py
    │   ├── lexer.py                # [Yasin - Selesai] PLY Lexer R-Like
    │   ├── ast_nodes.py            # [Yasin - Selesai] Dataclass AST Nodes & formatter
    │   ├── parser.py               # [Yasin - Selesai] PLY Yacc Syntax Analyzer
    │   ├── exec_statements.py      # [Nathasa] Evaluator print() & cat() (Kasus 1)
    │   ├── exec_expressions.py     # [Athallah] Evaluator Assign & Aritmatika (Kasus 2)
    │   └── exec_control_flow.py    # [Samuel] Evaluator if/else & while (Kasus 3 & 4)
    ├── sample_inputs/              # hello.r, SumAndAverage.r, BigNumber.r, ListOddNumber.r
    ├── tests/
    │   └── test_interpreter.py     # [Early] Automated unittest Project 2
    └── docs/
        └── LAPORAN_PROJECT2.md     # [Nathasa & Tim] Kerangka Laporan PDF & Video (Max 8m)
```

---

## Pembagian Tugas Project 2 (`interpreter/`)

Seluruh anggota bekerja secara setara (*flat teamwork*). Bagian **Core Lexer, AST, dan PLY Yacc Syntax Analyzer** sudah selesai disiapkan di `interpreter/src/` agar rekan tim dapat langsung mengimplementasikan modul evaluator, CLI, Streamlit UI, dan pengujian pada bagian masing-masing:

| No | NIM | Nama Lengkap | File & Tanggung Jawab Project 2 | Status Awal |
|---|---|---|---|---|
| 1 | `2802495051` | **Yasin Taryaqil Aghyar** | Restrukturisasi Repo, `src/lexer.py`, `src/ast_nodes.py`, & `src/parser.py` (PLY Yacc Syntax Analyzer) | **Selesai** |
| 2 | `2802438754` | **Nathasa Bintang Kayesa** | `src/exec_statements.py` (Evaluator `print`/`cat` — Kasus 1) & Laporan PDF (`docs/LAPORAN_PROJECT2.md`) | Template siap diisi |
| 3 | `2802521932` | **Athallah Rafif Rijal Belvana** | `src/exec_expressions.py` (Evaluator `<-`, `+ - * / %%` — Kasus 2) & Console CLI `rscript.py` (Score Max 90) | Template siap diisi |
| 4 | `2802431395` | **Samuel Tristan Ryansyah** | `src/exec_control_flow.py` (Evaluator `if/else`, `while`, perbandingan — Kasus 3 & 4) & Video Presentasi (Max 8 menit) | Template siap diisi |
| 5 | `2802515261` | **Early Achiril Putra** | **Streamlit Web App** `app.py` (Score Max 100) & Unit Tests (`tests/test_interpreter.py`) | Template siap diisi |

---

## Cara Setup & Menjalankan

### 1. Instalasi Dependensi
```bash
git clone https://github.com/Hyphen-14/r-script-lexer.git
cd r-script-lexer

python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Menjalankan Project 1 (`lexical-analyzer/`)
```bash
cd lexical-analyzer
python run_all.py
python -m unittest discover -s tests -p "test_*.py" -v
```

### 3. Menjalankan Project 2 (`interpreter/`)
- **Uji Syntax Analyzer / Parser (Bagian Yasin — sudah aktif)**:
  ```bash
  cd interpreter
  python src/parser.py --file sample_inputs/ListOddNumber.r
  ```
- **Console Mode Interpreter (setelah `rscript.py` & evaluator lengkap — Score Max 90)**:
  ```bash
  python rscript.py sample_inputs/hello.r
  python rscript.py sample_inputs/SumAndAverage.r
  python rscript.py sample_inputs/BigNumber.r
  python rscript.py sample_inputs/ListOddNumber.r
  ```
- **Streamlit Web App (setelah `app.py` lengkap — Score Max 100)**:
  ```bash
  streamlit run app.py
  ```

---

## Alur Kontribusi Git (Untuk Anggota Kelompok)
1. Tarik perubahan terbaru: `git pull origin main`
2. Buat branch sesuai bagian masing-masing:
   - `git checkout -b feat/p2-statements-nathasa`
   - `git checkout -b feat/p2-expressions-cli-athallah`
   - `git checkout -b feat/p2-controlflow-samuel`
   - `git checkout -b feat/p2-streamlit-tests-early`
3. Kerjakan file sesuai petunjuk di dalam komentar template & [`interpreter/README.md`](interpreter/README.md).
4. Commit, push, dan buat Pull Request ke branch `main`.
