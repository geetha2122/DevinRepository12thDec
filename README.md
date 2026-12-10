# Calculator App

A simple calculator app written in Python (issue #1).

Features a tkinter GUI and an interactive CLI, backed by a safe
AST-based expression evaluator (no `eval`). Supports `+`, `-`, `*`,
`/`, `//`, `%`, `**`, unary `+`/`-`, and parentheses.

## Requirements

- Python 3.10+
- `python3-tk` for the GUI (`sudo apt install python3-tk`); the CLI
  works with the standard library alone.

## Usage

```bash
python -m calculator            # launch the GUI (falls back to CLI if headless)
python -m calculator --cli      # interactive REPL
python -m calculator "2+3*4"    # evaluate one expression
```

In the REPL, type an expression and press Enter. `help` shows usage,
`quit`/`exit` leaves.

## Running tests

```bash
python -m unittest discover -s tests -v
```

## Project layout

```
calculator/
  __init__.py
  __main__.py    # entry point (GUI / CLI / one-shot)
  evaluator.py   # safe arithmetic evaluation
  gui.py         # tkinter interface
  cli.py         # interactive command-line interface
tests/
  test_evaluator.py
```
