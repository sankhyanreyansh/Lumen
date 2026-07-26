# Lumen Programming Language

Lumen is an interpreted, dynamically-typed programming language written from scratch in Python. Designed around clean syntax and modular compiler architecture, Lumen features a custom lexer, recursive-descent parser generating Abstract Syntax Trees (ASTs), and a post-order tree-walking interpreter.

---

## Features

* **Dynamic Typing:** Native support for integers, floats, booleans, and variables.
* **Expression Evaluation:** Full arithmetic operations with proper operator precedence.
* **Control Flow:** Truthiness evaluation, conditional branching (`if`/`else`), and iterative execution (`while` loops).
* **AST-Driven Architecture:** Hand-built lexer and recursive-descent parser producing clean Abstract Syntax Trees.

---

## Architecture Overview

Lumen processes source code through a three-stage pipeline:

1. **Lexical Analysis (`Lexer`):** Scans raw input text and converts character streams into a sequence of strongly-typed tokens.
2. **Parsing (`Parser`):** A recursive-descent parser consumes tokens to construct an Abstract Syntax Tree (AST) while enforcing operator precedence and grammatical rules.
3. **Execution (`Interpreter`):** A post-order tree-walking interpreter evaluates the AST nodes sequentially, maintaining state across variable declarations and control flow blocks.