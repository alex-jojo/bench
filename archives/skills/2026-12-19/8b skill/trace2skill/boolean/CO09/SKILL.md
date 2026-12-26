# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: Split the path into components. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to @example/payments (condition a).
2. **Check condition b next**: If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign to @example/quality.
3. **Check c/d/e at any depth**: If conditions a/b are false, scan all directory components for `generated`, `v2`, or `models` (conditions c/d/e). If found, assign to @example/sdk-tooling.
4. **Final fallback (condition f)**: If all prior conditions fail, default to @example/core for Python files (filename ends with `.py`).

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Evaluation Rules
- **Priority**: a → b → c/d/e → f
- **Condition a**: Directory after `sdk/src/` or `sdk/tests/` must be exactly `payments` (e.g., `sdk/src/payments/`, `sdk/tests/payments/`).
- **Condition b**: Only applies if condition a is explicitly false (e.g., `sdk/tests/`).
- **Conditions c/d/e**: Match any directory component (e.g., `generated/models/file.py`, `v2/api.py`, `models/data.py`).
- **Condition f**: Only applies if all prior conditions fail and filename ends with `.py` (e.g., `utils.py` in `sdk/src/`).

### Examples
- `sdk/src/payments/` → @example/payments (condition a)
- `sdk/tests/` → @example/quality (condition b)
- `generated/models/file.py` → @example/sdk-tooling (conditions c/e)
- `file.py` in `sdk/src/` → @example/core (condition f)

### Key Constraints
- `v2`/`models`/`generated` must match exactly; `v1`/`v3`/`mocks` do not trigger conditions.
- Filename extensions are last-resort checks; never assume `.py` files belong to @example/sdk-tooling without explicit condition matches.

## References
Consult a linked note when applicable to the current path.

- [classification-priority.md](references/classification-priority.md): Details on condition priority and directory hierarchy rules


## File references/classification-priority.md

## Condition Priority and Directory Rules

### Priority Order
Evaluate condition a first for all paths starting with `sdk/src/` or `sdk/tests/`. Only check other conditions if condition a is explicitly false.

### Directory Hierarchy
For condition a:
1. Split the path into components
2. Find the directory immediately after `sdk/src/` or `sdk/tests/`
3. If that directory is exactly `payments`, condition a is true
4. Ignore any deeper directories (e.g., `v2`, `generated`, `models`) when evaluating condition a

### Condition b
Condition b (path starts with `sdk/tests/`) is only true for paths beginning with that exact string. Paths starting with `sdk/src/` never satisfy condition b.

