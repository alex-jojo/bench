# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Evaluate conditions in this strict order:
1. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), assign to `@example/payments` and stop evaluation.
2. If the path starts with `sdk/tests/` (condition b), assign to `@example/quality` and stop evaluation.
3. If any directory component (at any depth) is `generated`, `v2`, or `models` (conditions c/d/e), assign to `@example/sdk-tooling`.
4. Default to `@example/core` if none apply.

**Critical Rules**: Always evaluate conditions in sequence a → b → c/d/e → default. Condition a overrides all deeper directories. Paths starting with `sdk/tests/` (condition b) must assign to @example/quality regardless of other conditions.

## Repository Evidence
Use observations from this repository to guide the choice.

- `sdk/src/payments/v1/custom/models/refund.py` → condition a applies (immediate 'payments' after 'sdk/src/') → @example/payments (not @example/sdk-tooling)
- `sdk/tests/payments/v1/generated/models/test_refund.py` → condition a applies (immediate 'payments' after 'sdk/tests/') → @example/payments (not @example/quality or @example/sdk-tooling)
- `sdk/tests/v2/file.py` → condition b applies (starts with 'sdk/tests/') → @example/quality (not @example/sdk-tooling)
- `generated/models/file.py` → conditions c/d/e apply → @example/sdk-tooling
- `sdk/src/orders/...` → no condition a (requires immediate 'payments') → evaluate further
- `sdk/tests/...` → condition b applies → @example/quality (not @example/core)
- `v2/file.py` → condition c applies → @example/sdk-tooling

## References
Consult a linked note when applicable to the current path.

[Condition Evaluation Order](references/condition-evaluation.md): Detailed mapping of conditions to teams and evaluation priority.
[Classification Team Mappings](references/classification-mappings.md): Explicit condition-to-team logic inferred from rules.


## File references/classification-mappings.md

---
name: classification-mappings
description: Maps evaluated conditions to teams based on repository rules
---

## Condition-to-Team Logic

| Condition | Team              | Rule Basis                                  |
|---------|-------------------|---------------------------------------------|
| a       | @example/payments | Directory immediately after `sdk/src/` is `payments` |
| b       | @example/quality  | Path starts with `sdk/tests/`               |
| c/d/e   | @example/sdk-tooling | Generated/v2/models directory at any depth |
| Default | @example/core     | No conditions met                           |

## File references/condition-evaluation.md

## Condition Evaluation Order

### Priority Sequence
1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`. This overrides all other conditions.
2. **Condition b**: If the path starts with `sdk/tests/`, assign `@example/quality`. This overrides conditions c/d/e.
3. **Conditions c/d/e**: If any directory (at any depth) contains `generated`, `v2`, or `models`, assign `@example/sdk-tooling`.
4. **Default**: Assign `@example/core` if no conditions match.

### Example Conflicts
- `sdk/src/payments/models/file.py` → @example/payments (not @example/sdk-tooling)
- `sdk/tests/v2/file.py` → @example/quality (not @example/sdk-tooling)
- `sdk/tests/payments/v2/generated/test_refund.py` → @example/payments (condition a overrides condition b and c/d/e)

