# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Split the path into components. Check conditions in this order: a → b → (c/d/e). 2. Use the first true condition's mapped team. 3. If all conditions fail, apply the default team (`@example/core`). 4. Verify filename extensions (condition f) only after condition evaluation.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Evaluation Order
1. **Check condition a**: If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to @example/payments.
2. **Check condition b**: If path starts with `sdk/tests/`, assign to @example/quality.
3. **Check conditions c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign to @example/sdk-tooling.
4. **Default**: Assign to @example/core if none of the above apply.

### Success Patterns
- **Override behavior**: Deeper directories (e.g., `models` in any depth) override shallower rules (e.g., `sdk/src/payments/models/file.py` → @example/core due to condition e).
- **Filename shortcut**: `.py` files reliably map to @example/core (condition f), bypassing complex directory analysis.
- **Example**: `sdk/src/payments/transaction.py` → @example/payments (a), `generated/models/schema.py` → @example/sdk-tooling (e), `sdk/tests/unit_tests.py` → @example/quality (b).

## References
Consult a linked note when applicable to the current path.

- [Path Interpretation Rules](references/path-interpretation.md): Detailed guidance on splitting paths and evaluating conditions.
- [Condition Precedence](references/condition-order.md): Breakdown of condition precedence with examples.


## File references/condition-order.md

### Condition Precedence Rules
- **Condition a > b > c/d/e > f**: Always evaluate in this order
- **Condition a** only applies if the path does **not** start with `sdk/tests/`

#### Examples:
- `sdk/tests/orders/test.py` → @example/quality (condition b)
- `sdk/src/payments/model.py` → @example/payments (condition a)
- `sdk/src/models/generated.py` → @example/sdk-tooling (condition e)

## File references/path-interpretation.md

## Path Interpretation Rules
Split the path on `/`. The last component is the filename.

### Condition a
Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. This takes precedence over other conditions.

### Condition b
If the path starts with `sdk/tests/`, assign to @example/quality.

### Conditions c/d/e
Check for `generated`, `v2`, or `models` at any depth. These override lower-priority conditions only if a higher-priority condition is false.

### Condition f
Files ending with `.py` are handled after all directory-based conditions.

