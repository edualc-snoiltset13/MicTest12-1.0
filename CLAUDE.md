# CLAUDE.md

Guidance for AI assistants (and humans) working in the **MicTest12-1.0** repository.

## ⚠️ Read this first: scope mismatch

This repo contains **two unrelated things**, and they do not match:

- **`SRS.md`** — a polished, IEEE-830-style Software Requirements Specification for a
  *browser-based microphone-testing utility* (Web Audio API, level metering, SNR, latency,
  recording, etc.). It is **aspirational/forward-looking**.
- **The actual code** — a simple **calculator**, shipped in two independent forms: a Python
  CLI (`calc.py`) and a standalone HTML page (`calculator.html`).

The SRS itself acknowledges this gap (see its opening disclaimer and open-questions section).
**Do not assume the code implements the SRS.** When asked to "work on the project," clarify
whether the task targets the calculator code that exists or the mic-tester described in the SRS.

## Repository layout

```
MicTest12-1.0/
├── README.md          # One-line placeholder ("Tester test 1.0")
├── SRS.md             # Requirements spec for an (unimplemented) mic-testing web app
├── calc.py            # Python CLI calculator (the real, runnable code)
├── calculator.html    # Self-contained HTML5 + vanilla-JS calculator UI
└── .gitignore         # Broad template (Android/Gradle, Python bytecode, IDE files)
```

There is **no build system, package manager, dependency file, test suite, linter, or CI** in
this repo. Keep additions minimal and dependency-free unless the task explicitly calls for more.

## `calc.py` — Python CLI calculator

Pure functions, no classes, no external dependencies. Python 3.

| Function | Behavior |
|----------|----------|
| `add(a, b)` / `subtract(a, b)` / `multiply(a, b)` | Basic arithmetic |
| `divide(a, b)` | Raises `ValueError("Cannot divide by zero")` when `b == 0` |
| `calculate(a, op, b)` | Dispatches via the `OPERATIONS` dict; raises `ValueError(f"Unknown operator: {op}")` for unsupported ops |
| `sum_evens(numbers)` | Sum of even numbers in an iterable |
| `main()` | Interactive prompt: reads two numbers + an operator, prints the result, catches `ValueError` |

`OPERATIONS` maps `"+" "-" "*" "/"` to the four arithmetic functions. Entry point guarded by
`if __name__ == "__main__": main()`.

**Run:** `python calc.py` (interactive).

## `calculator.html` — web calculator

A single self-contained file (HTML + CSS + JS, no frameworks, no network calls, no build step).

- Vanilla-JS **IIFE state machine** tracking `current`, `previous`, `operator`, plus
  `justEvaluated` / `_awaitingOperand` flags.
- Supports digits, `+ − × ÷`, `=`, `AC`, sign toggle (`+/−`), `%`, and decimals.
- **Keyboard input** (digits, operators, `Enter`/`=`, `Escape` to clear, `%`).
- Dark-mode aware (`prefers-color-scheme`, CSS custom properties), responsive layout, basic
  a11y (`aria-label`, `aria-live`). `formatNumber` rounds to 12 decimals and shows `Error`
  for non-finite results.

**Run:** open the file directly in any modern browser — no server needed.

## Conventions

- **Python:** PEP 8, `snake_case`, errors via exceptions, functional/stateless style.
- **JS:** IIFE encapsulation, `camelCase`, `data-*` attributes for DOM binding, no globals.
- Keep the calculator implementations **standalone and dependency-free**.
- `calc.py` and `calculator.html` are **separate implementations** — they share no code.
  If you change calculator behavior, decide deliberately whether both need updating.

## Git workflow

- Active development branch: **`claude/claude-md-docs-0ojcu`**.
- Commit with clear, descriptive messages; push with `git push -u origin <branch>`.
- **Do not open a pull request unless explicitly asked.**

## Good first improvements (if requested)

- Add tests for `calc.py` (e.g. `pytest`) — none exist today.
- Reconcile the SRS with reality (either implement the mic-tester or repoint the SRS at the calculator).
- Trim the overly broad `.gitignore` to what this repo actually needs.
