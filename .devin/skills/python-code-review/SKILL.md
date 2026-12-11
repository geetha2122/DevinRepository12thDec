---
name: python-code-review
description: Review Python source code for bugs, security, style, and performance issues — read-only, does not modify code
argument-hint: "[file or directory]"
allowed-tools:
  - read
  - grep
  - glob
  - exec
permissions:
  deny:
    - edit
    - write
---

# Python Code Review

Review the Python source code the user points to (a file, directory, or the
whole project if unspecified). This is a **read-only review**: report issues
and suggested changes, but never modify, create, or delete any file — unless
the user explicitly asks for fixes after seeing the review.

## Scope

- If the user names files/directories, review those. Otherwise find Python
  files with glob (`**/*.py`), skipping `.venv`, `venv`, `node_modules`,
  `__pycache__`, and `build`/`dist` directories.
- Read every file under review fully; use grep to trace how functions are
  called elsewhere before flagging something a caller may already handle.
- You may run read-only commands to verify findings, e.g.
  `python -m py_compile <file>` for syntax checking, or short `python -c`
  snippets that import/execute code paths in question. Do not run commands
  that write files or have side effects.

## What to check

### 1. Syntax errors
- Anything `py_compile` or `ast.parse` rejects: bad indentation, unclosed
  brackets, invalid keywords, mixing tabs and spaces.

### 2. Logical errors
- Off-by-one errors, wrong operators (`=` vs `==`, `is` vs `==` on values),
  inverted conditions, unreachable code, mutable default arguments, incorrect
  loop boundaries, wrong variable used, missing returns, incorrect
  precedence/associativity assumptions.

### 3. Exception handling
- Bare `except:` or `except Exception` swallowing real bugs; catching too
  narrowly so unexpected exceptions crash; exceptions raised but never caught
  at the appropriate boundary; `try` blocks that are too broad; cleanup that
  should be `finally`/context managers; error paths that lose the original
  traceback or message.

### 4. PEP 8 compliance
- Naming (`snake_case` functions/variables, `PascalCase` classes,
  `UPPER_CASE` constants), line length, import ordering/unused imports,
  whitespace around operators, two blank lines around top-level defs,
  docstring conventions. Flag deviations that hurt readability — do not
  nitpick every style preference.

### 5. Code duplication
- Repeated blocks that should be extracted into functions, copy-pasted logic
  with only literal differences, parallel code paths that have already
  diverged.

### 6. Security vulnerabilities
- `eval`/`exec` on untrusted input, unsafe deserialization (`pickle`,
  `yaml.load` without `SafeLoader`), SQL/command injection via string
  formatting, hardcoded secrets/credentials, weak crypto (`md5`, `sha1`,
  `random` for tokens), missing input validation, path traversal, `shell=True`
  in subprocess, resource-exhaustion vectors (unbounded `**`, recursion,
  unbounded input sizes).

### 7. Performance issues
- O(n²) loops that should use sets/dicts, repeated work inside loops,
  string concatenation in loops, loading whole files/collections into memory,
  unnecessary copies, unbounded recursion, blocking calls where concurrency
  is expected.

## Verification

- Reproduce suspected bugs where practical (short `python -c` probes) rather
  than reporting guesses. Mark anything you could not verify as
  "unverified — needs confirmation".
- Do not report an issue you are not reasonably confident is real; a short
  accurate list beats a long speculative one.

## Output format

Group findings by severity: **Critical** → **High** → **Medium** → **Low** →
**Nit**. For each issue report:

```
### [Severity] Short title — file.py:LINE

**Issue:** What is wrong and why it matters.

**Recommended correction:** The fix approach in one or two sentences.

**Suggested change:**
```python
# Before (file.py:LINE)
<current code>

# After
<proposed code>
```
```

End with a brief summary: counts per severity, the most important fix to make
first, and anything notable the code does well. If no issues are found, say
so plainly — do not invent findings.
