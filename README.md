# Lumen

Lumen is a small interpreted programming language written in Python. It uses a
hand-written lexer, a recursive-descent parser, and a tree-walking interpreter.

## What it supports

- integers and floats
- booleans produced by comparisons (`==`, `!=`, `<`, `>`, `<=`, `>=`)
- variables declared with `let` and reassigned with `=`
- arithmetic (`+ - * /`), parentheses, and unary `+` / `-`
- `and`, `or`, and `not`
- `if` / `elif` / `else` and `while`

One statement per line.

## Run

```bash
cd Lumen
python3 shell.py
```

Type a line and press Enter. `exit` or Ctrl-D quits.

```text
>>> let x = 5
>>> while x < 8 run x = x + 1
>>> x
<INT>8
```

No dependencies beyond Python 3.

## Files

- `shell.py` — interactive REPL
- `lexer.py` — source text to tokens
- `parser.py` — tokens to an AST
- `interpreter.py` — evaluates the AST
- `data.py` — variable storage
- `token_.py` — token types
