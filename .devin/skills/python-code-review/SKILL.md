---
name: python-code-review
description: Review Python source code for syntax, logic, exception handling, PEP 8, duplication, security, and performance issues
argument-hint: "[files or directory — default: all .py files]"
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

Review Python source code. Review the files/directories the user specified; if none were given, review every `*.py` file in the project (exclude `.venv/`, `venv/`, `__pycache__/`).

**IMPORTANT: This is a read-only review. Do NOT modify any code unless the user explicitly asks you to. Report findings only.**

## Scope

1. **Syntax errors** — verify each file compiles (`python3 -m py_compile <file>` is a fast way to check)
2. **Logical errors** — incorrect operators, off-by-one errors, wrong variable use, unreachable code, wrong return values, mutable default arguments, incorrect conditionals
3. **Exception handling** — bare `except:`, overly broad `except Exception`, swallowed exceptions (`except: pass`), missing error handling on risky operations, wrong exception types caught
4. **PEP 8 compliance** — naming conventions, line length, indentation, import ordering, spacing; run `ruff`, `flake8`, or `pylint` if available in the project
5. **Code duplication** — repeated blocks that should be extracted into functions
6. **Security vulnerabilities** — `eval`/`exec` on input, `subprocess` with `shell=True`, hardcoded secrets/credentials, SQL injection via string formatting, `pickle`/`yaml.load` on untrusted data, `assert` used for validation, weak crypto (md5/sha1 for passwords)
7. **Performance issues** — O(n²) loops that could be O(n), string concatenation in loops, repeated work inside loops, loading whole files when streaming would do, unbounded recursion

## Output format

For each issue found, report:

- **Issue description** — what the problem is and why it matters
- **Severity** — Critical / High / Medium / Low / Info
- **File and line number** — exact location (use `<ref_snippet>` tags so locations are clickable)
- **Recommended correction** — what to change
- **Suggested code changes** — a concrete before/after snippet

Order findings by severity (Critical first). End with a brief summary: total issues by severity, and an overall assessment. If no issues are found in a category, say so explicitly rather than omitting it.

Verify suspected bugs before reporting them — trace the code path, and where cheap, reproduce the behavior with `exec` (e.g., a one-off `python3 -c "..."` check). Do not report issues you have not confirmed or cannot explain.
