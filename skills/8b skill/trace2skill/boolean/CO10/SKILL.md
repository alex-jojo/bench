# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: If the path contains `sdk/src/payments/` or `sdk/tests/payments/` as the immediate subdirectory, assign to `@example/payments`. This overrides all other conditions.
2. **Check condition b**: If the path starts with `sdk/tests/` but does not match condition a, assign to `@example/quality`.
3. **Check conditions c/d/e**: If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`.
4. **Default**: If none apply, assign to `@example/core` unless the file ends with `.py`, which defaults to `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition-to-Team Mapping
- **Condition a** (payments directory): @example/payments
- **Condition b** (sdk/tests/ path): @example/quality
- **Condition c/d/e** (generated/v2/models directory): @example/sdk-tooling
- **Default**: @example/core

### Evaluation Order
Check conditions **a → b → (c/d/e)** sequentially. The first true condition determines the team. Never skip or reorder conditions.

### Critical Examples
- **Payments override**: `sdk/tests/payments/test_utils.py` → @example/payments (a overrides b)
- **Directory hierarchy**: `sdk/tests/payments/v2/generated/models/test_refund.py` → @example/payments (a takes priority over c/d/e)
- **Generated directory**: `sdk/src/payments/generated/models/refund.py` → @example/payments (a overrides c)
- **Test file classification**: `sdk/tests/payments/test_utils.py` → @example/payments (not automatically quality)
- **Default for .py**: `sdk/src/utils/helper.py` → @example/core

## References
Consult a linked note when applicable to the current path.


## References

## References
- [Path Rules](references/path-rules.md): Detailed explanation of path interpretation conditions

## File references/path-rules.md

## Path Interpretation Conditions

### Condition a
Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.

### Condition b
Confirm the path starts with `sdk/tests/`.

### Condition c/d/e
Look for `generated`, `v2`, or `models` at any depth in the directory structure.

### Evaluation Order
Always check a → b → (c/d/e) sequentially.

