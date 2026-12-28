# R-Like Lexer (PLY)
# Group 2 - LD07

from __future__ import annotations

from dataclasses import dataclass
import ply.lex as lex


# Token and error records
@dataclass(frozen=True)
class TokenRecord:
    line: int
    column: int
    token_type: str
    value: object
    lexpos: int


@dataclass(frozen=True)
class LexerErrorRecord:
    line: int
    column: int
    character: str
    lexpos: int


# Reserved keywords
reserved = {
    "print": "PRINT",
    "cat": "CAT",
    "if": "IF",
    "else": "ELSE",
    "while": "WHILE",
    "TRUE": "BOOLEAN",
    "FALSE": "BOOLEAN",
}

# Token list
tokens = [
    "ID",
    "NUMBER",
    "STRING",
    "ASSIGN",
    "MODULO",
    "PLUS",
    "MINUS",
    "TIMES",
    "DIVIDE",
    "LE",
    "GE",
    "EQ",
    "NE",
    "LT",
    "GT",
    "LPAREN",
    "RPAREN",
    "LBRACE",
    "RBRACE",
    "COMMA",
    "SEMICOLON",
] + sorted(set(reserved.values()))

# Operator regex rules
t_ASSIGN = r"<-"
t_MODULO = r"%%"
t_LE = r"<="
t_GE = r">="
t_EQ = r"=="
t_NE = r"!="

t_PLUS = r"\+"
t_MINUS = r"-"
t_TIMES = r"\*"
t_DIVIDE = r"/"
t_LT = r"<"
t_GT = r">"

# Delimiter regex rules
t_LPAREN = r"\("
t_RPAREN = r"\)"
t_LBRACE = r"\{"
t_RBRACE = r"\}"
t_COMMA = r","
t_SEMICOLON = r";"

# Ignored whitespace
t_ignore = " \t\r"


# Complex token rules
def t_COMMENT(t: lex.LexToken) -> None:
    r"\#[^\n]*"
    return None


def t_STRING(t: lex.LexToken) -> lex.LexToken:
    r'["\u201c](?:\\.|[^"\\\u201d\n])*["\u201d]|[\'\u2018](?:\\.|[^\'\\\u2019\n])*[\'\u2019]'
    t.value = t.value[1:-1]
    return t


def t_NUMBER(t: lex.LexToken) -> lex.LexToken:
    r"\d+(?:\.\d+)?"
    t.value = float(t.value) if "." in t.value else int(t.value)
    return t


def t_ID(t: lex.LexToken) -> lex.LexToken:
    r"[a-zA-Z_][a-zA-Z0-9_.]*"
    t.type = reserved.get(t.value, "ID")
    return t


def t_newline(t: lex.LexToken) -> None:
    r"\n+"
    t.lexer.lineno += len(t.value)


# Column and error handling
def find_column(source_text: str, lexpos: int) -> int:
    last_newline = source_text.rfind("\n", 0, lexpos)
    if last_newline < 0:
        return lexpos + 1
    return lexpos - last_newline


def t_error(t: lex.LexToken) -> None:
    col = find_column(t.lexer.lexdata, t.lexpos)
    t.lexer.errors.append(
        LexerErrorRecord(
            line=t.lexer.lineno,
            column=col,
            character=t.value[0],
            lexpos=t.lexpos,
        )
    )
    t.lexer.skip(1)


# Lexer builder and tokenizer
def build_lexer(**kwargs) -> lex.Lexer:
    lexer = lex.lex(**kwargs)
    lexer.errors = []
    lexer.lineno = 1
    return lexer


def tokenize_code(source_code: str) -> tuple[list[TokenRecord], list[LexerErrorRecord]]:
    lexer = build_lexer()
    lexer.input(source_code)
    records: list[TokenRecord] = []
    while True:
        tok = lexer.token()
        if not tok:
            break
        records.append(
            TokenRecord(
                line=tok.lineno,
                column=find_column(source_code, tok.lexpos),
                token_type=tok.type,
                value=tok.value,
                lexpos=tok.lexpos,
            )
        )
    return records, list(lexer.errors)
