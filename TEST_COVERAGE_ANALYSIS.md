# Test Coverage Analysis & Improvement Proposal — MicTest12-1.0

> Status: **analysis & proposal only**. This document does not add tests or test
> tooling; it inventories the current state and recommends a prioritized path to
> meaningful coverage.

## 1. Summary

| Metric | Value |
|---|---|
| Test files | **0** |
| Test framework | none configured |
| CI running tests | none |
| Estimated coverage | **~0%** |
| SRS target (NFR-7) | **≥ 80%** unit-test coverage |

The project ships two independent components — a Python CLI calculator
(`calc.py`) and a web calculator (`calculator.html`) — with **no automated tests
of any kind**. The repository's own requirements spec (`SRS.md`, NFR-7) calls for
≥80% unit-test coverage, so the gap between specification and reality is large.
The Python functions are pure and trivially testable, making this a high-ROII
quick win.

## 2. Inventory: source vs. tests

| Source | What it contains | Existing tests | Coverage |
|---|---|---|---|
| `calc.py` | `add`, `subtract`, `multiply`, `divide` (raises `ValueError` on /0), `calculate` (operator dispatcher + validation), `sum_evens`, `main()` CLI loop | none | 0% |
| `calculator.html` (inline JS) | state machine: `compute`, `equals`, `chooseOperator`, `inputDigit`, `inputDot`, `applyPercent`, `toggleSign`, `formatNumber`, `clearAll`, keyboard/click handlers | none | 0% |

There are no `tests/` directory, no `conftest.py`/`pytest.ini`/`tox.ini`, no
`package.json`/Jest config, and no `.github/workflows/`.

## 3. Prioritized roadmap

### P1 — Unit tests for `calc.py` (quick win, highest ROI)
Pure functions, no I/O, testable as-is. Recommend **pytest** (stdlib `unittest`
is an acceptable zero-dependency alternative).

- `add` / `subtract` / `multiply`: happy paths, negatives, floats, zero.
- `divide`: normal division **and** that `divide(x, 0)` raises `ValueError`
  with the expected message.
- `calculate`: dispatches to each operator correctly **and** raises
  `ValueError` on an unknown operator (e.g. `"%"`, `""`).
- `sum_evens`: typical list, empty list (→0), all-odd list (→0), negatives,
  mix; consider behavior with floats.
- `main()`: extract or test via monkeypatched `input`/`capsys` to cover the
  happy path and the `ValueError` error branch without manual interaction.

### P2 — JS calculator logic tests
The calculator's state machine is the highest-complexity, highest-risk code.
Recommend **Jest + jsdom**. To make it testable, extract the inline `<script>`
from `calculator.html` into a module (e.g. `calculator.js`) and import it.

- `compute(a, b, op)` for all four operators incl. division-by-zero display.
- `equals()` and chained operations (e.g. `2 + 3 * 4`), repeated `=`.
- `formatNumber()` floating-point rounding / precision.
- `applyPercent()` and `toggleSign()` edge cases (zero, negatives, after `=`).
- `clearAll()` / state reset; keyboard handlers (Enter, Escape, digits, ops).

### P3 — Tooling & CI
- Add a minimal `.github/workflows/` job running `pytest` (with coverage) and
  the JS suite on every push/PR.
- Enforce the SRS NFR-7 target (≥80%) via a coverage gate
  (`pytest --cov`, `jest --coverage`).

## 4. Recommended tooling

| Concern | Recommendation |
|---|---|
| Python tests | `pytest` (+ `pytest-cov`) |
| JS tests | `jest` + `jsdom` (requires extracting inline script to a module) |
| Coverage gate | `pytest --cov`, `jest --coverage`, fail under 80% |
| CI | GitHub Actions workflow running both suites |

## 5. Suggested first test cases (seed the suite)

```python
# test_calc.py
import pytest
from calc import add, divide, calculate, sum_evens

def test_add_basic():            assert add(2, 3) == 5
def test_divide_by_zero():       # error path is the most important
    with pytest.raises(ValueError):
        divide(1, 0)
def test_calculate_unknown_op():
    with pytest.raises(ValueError):
        calculate(1, "%", 2)
def test_sum_evens_mixed():      assert sum_evens([1, 2, 3, 4]) == 6
def test_sum_evens_empty():      assert sum_evens([]) == 0
```

## 6. Out of scope (this task)
Writing the tests above, adding frameworks/dependencies, extracting the JS
module, and adding CI. These are recommendations; implementation is deferred.
