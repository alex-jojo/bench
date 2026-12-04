# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the file path by `/` and identify the filename.
2. Check condition a: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
3. If not, check condition b: If the path starts with `sdk/tests/`, assign `@example/quality`.
4. If not, check condition c/d/e: If any directory component (at any depth) is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.
5. If none apply, use the default `@example/core`.
6. Prioritize condition a over b when both apply (e.g., `sdk/tests/payments/` maps to `@example/payments` despite condition b).

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Evaluation Order
- **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`) > **b** (`sdk/tests/` prefix) > **c/d/e** (`generated`, `v2`, or `models` in any directory)
- Always validate condition a first, ignoring filename/business logic/nested `payments` directories.
- Only evaluate lower-priority conditions if higher conditions are not met.

### Critical Failures from H03
- Misassociated condition c/d/e with @example/quality instead of @example/sdk-tooling
- Skipped evaluation of conditions a and b when path contained `generated/models`
- Required explicit condition-team mapping table
- Must enforce strict a → b → c/d/e evaluation order
- Path components must be analyzed systematically, not by file content or business purpose

### Success Patterns
- **H07**: Default team (`@example/core`) applied correctly for `docs/README.md`
- **H08**: `sdk/tests/payments/` unambiguously maps to `@example/payments`
- **H14**: Paths with `v2`/`models` directories (e.g., `sdk/src/v2/models/file.py`) map to `@example/sdk-tooling`
- **H18**: Default team applied correctly for `sdk/src/other/payments/test.py` (no condition matches)

## References
Consult a linked note when applicable to the current path.

[Condition Evaluation Rules](references/classification-evidence.md) - Detailed rules for evaluating path components against conditions a-f.


## File references/classification-evidence.md

---
name: classification-evidence
description: Detailed rules for evaluating path components against conditions a-f.
---

## Condition Evaluation Rules

### Condition a
- Applies if the directory **immediately after** `sdk/src/` or `sdk/tests/` is **exactly** `payments`.
- Example: `sdk/src/payments/` or `sdk/tests/payments/` → satisfies a.
- Later directories named `payments` (e.g., `sdk/src/other/payments/`) **do not** satisfy a.

### Condition b
- Applies if the **full path starts with** `sdk/tests/`.
- Example: `sdk/tests/any/path/file.py` → satisfies b.

### Condition c/d/e
- Any directory component (at any depth) matches `generated`, `v2`, or `models`.
- Example: `generated/models/file.py` satisfies **all three** (c, d, e).

### Priority Order
Conditions are evaluated in this order: a → b → (c/d/e). If none match, use the default team `@example/core`.

