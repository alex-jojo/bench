# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/` and identify the filename.
2. Check conditions in this strict order:
   a. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments` and stop evaluating.
   b. If the path starts with `sdk/tests/`, assign to `@example/quality`.
   c. If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/core`.
   d. Default to `@example/sdk-tooling` if none of the above apply.

## Repository Evidence
Use observations from this repository to guide the choice.

### Critical Evaluation Order Examples
- `sdk/src/payments/v2/models/file.py` → `@example/payments` (condition a takes precedence over nested `models`)
- `sdk/tests/payments/file.py` → `@example/quality` (condition b overrides condition a)
- `sdk/src/other/models/file.py` → `@example/core` (condition c/d/e applies)
- `lib/file.py` → `@example/sdk-tooling` (default case)

Always evaluate conditions in the order: a → b → c/d/e → default.

**Key Rule**: Condition c/d/e applies to any directory component (e.g., `generated`, `v2`, `models`) at any depth, not filenames. Example: `sdk/src/v2/models/file.py` → `@example/core`.

## References
Consult a linked note when applicable to the current path.

[Condition Evaluation Order](references/evaluation-order.md): Detailed rules for prioritizing path components.
[classification-evidence.md](references/classification-evidence.md): Examples of nested directory evaluation and condition priority conflicts.


## File references/classification-evidence.md

---
name: classification-evidence
description: Examples of nested directory evaluation
---

## Nested Directory Evaluation Examples

### Example 1: `sdk/src/payments/v2/models/file.py`
- Condition a: ✅ (`payments` is immediately after `sdk/src/`)
- Condition b: ❌
- Condition c/d/e: ✅ (`v2` and `models` present)
- **Outcome**: Condition a takes precedence, so `@example/payments` is correct.

### Example 2: `sdk/src/other/models/file.py`
- Condition a: ❌ (`other` is after `sdk/src/`)
- Condition b: ❌
- Condition c/d/e: ✅ (`models` present)
- **Outcome**: `@example/core` is correct.

### Example 3: `sdk/tests/payments/file.py`
- Condition a: ✅ (`payments` is immediately after `sdk/tests/`)
- Condition b: ✅ (path starts with `sdk/tests/`)
- **Outcome**: Condition b takes precedence, so `@example/quality` is correct.

### Example 4: `sdk/tests/v2/models/file.py`
- Condition a: ❌ (`v2` is after `sdk/tests/`)
- Condition b: ✅ (path starts with `sdk/tests/`)
- **Outcome**: `@example/quality` is correct.

## File references/evaluation-order.md

---
name: evaluation-order
description: Condition precedence rules for path classification
---

## Condition Evaluation Order

1. **Immediate 'payments' check (condition a)**
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments` and stop evaluating.

2. **Test path check (condition b)**
   - If the path starts with `sdk/tests/`, assign to `@example/quality`.

3. **Nested directory check (conditions c/d/e)**
   - If any directory component is `generated`, `v2`, or `models` at any depth, assign to `@example/core`.

4. **Default**
   - If none of the above apply, assign to `@example/sdk-tooling`.

## Example
For `sdk/src/payments/v2/generated/models/refund.py`:
- Condition a applies (immediate 'payments') → `@example/payments` takes precedence over nested `v2`/`models`.

