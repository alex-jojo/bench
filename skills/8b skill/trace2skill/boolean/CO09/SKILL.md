# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check conditions c/d/e**: If any directory component is `generated`, `v2`, or `models` at any depth, assign to `@example/sdk-tooling`.
4. **Check filename (f)**: If the filename ends with `.py`, assign to `@example/sdk-tooling` (unless overridden by earlier conditions).
5. **Default to `@example/core`**: If none of the above apply, use `@example/core` for non-.py files.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Priority
1. **Condition a (payments directory)**: Highest priority (e.g., `sdk/tests/payments/` → @example/payments).
2. **Condition b (sdk/tests/)**: Second priority (e.g., `sdk/tests/orders/` → @example/quality).
3. **Conditions c/d/e (generated/v2/models)**: Third priority (e.g., `generated/models/file.py` → @example/sdk-tooling).
4. **Filename check (f)**: Last check (e.g., `sdk/src/payments/transaction.py` → @example/sdk-tooling if not overridden).
5. **Default**: `@example/core` for non-.py files not matching earlier conditions.

### Examples
- `sdk/src/payments/order.py` → condition a → @example/payments
- `sdk/tests/v2/models/test.py` → condition b → @example/quality
- `sdk/src/generated/code.py` → condition c → @example/sdk-tooling
- `sdk/tests/nonpayments/file.py` → default → @example/core

## References
Consult a linked note when applicable to the current path.

- [Condition Evaluation Rules](references/condition-evaluation.md): Detailed guidance for systematic path analysis.


## File references/condition-evaluation.md

## Condition Evaluation Rules
- **Condition a**: Check the immediate directory after `sdk/src/` or `sdk/tests/` for `payments`.
- **Condition b**: Check if path starts with `sdk/tests/`.
- **Conditions c/d/e**: Scan all directory components for `generated`, `v2`, or `models` at any depth.
- **Order matters**: Evaluate a → b → c/d/e sequentially.
- **Filename check**: Only apply condition f (`.py` files) if no other conditions match.

