---
paths:
  - "**/*.py"
---

# Python snippet rules

- Beginner-level practice code: favor plain, readable Python over clever idioms (no comprehensions-in-comprehensions, decorators, dataclasses unless asked).
- Standard library only. Each script is self-contained — no imports between scripts.
- Scripts run top-level code on import; that's fine. Add `if __name__ == "__main__":` only when writing a new script or when asked.
- Match the file's existing naming and style (some use camelCase, e.g. `buildTree`, `secretNumber`); use PEP 8 `snake_case` only in new files. Don't reformat untouched lines.
- Wrap `int(input())` in `try/except ValueError` only when asked to fix input handling.
- Recursion with mutable defaults: use `path=None` then `path = []` (pattern already used in `BTS.py`).
- After editing, verify with `py -3.15 -m py_compile "<file>"`; run it with `py -3.15 "<file>"` (pipe input if it calls `input()`).
