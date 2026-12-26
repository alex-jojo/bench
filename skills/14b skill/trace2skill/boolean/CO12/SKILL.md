# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/`, identify the filename.
2. Evaluate conditions in strict order: a → b → c/d/e.
3. For condition a: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
4. For condition b: If the path starts with `sdk/tests/`, assign `@example/quality`.
5. For conditions c/d/e: If any directory component contains `generated`, `v2`, or `models` at any depth, assign `@example/sdk-tooling`.
6. Default to `@example/core` if no conditions match.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Evaluation Hierarchy
1. **Condition a** (`payments` directory after `sdk/src/` or `sdk/tests/`): Assign `@example/payments`.
2. **Condition b** (`sdk/tests/` prefix): Assign `@example/quality`.
3. **Conditions c/d/e** (`generated`, `v2`, or `models` in any directory): Assign `@example/sdk-tooling`.
4. **Default**: Assign `@example/core`.

### Key Implementation Notes
- Conditions c/d/e apply at any depth (e.g., `generated/models/file.py` satisfies both c and e).
- Always evaluate in strict order: a → b → c/d/e → default.

### Examples
- `sdk/tests/payments/processor.py` → `@example/payments` (condition a)
- `sdk/tests/utils/test.py` → `@example/quality` (condition b)
- `generated/models/card.py` → `@example/sdk-tooling` (condition c)
- `sdk/src/core/config.py` → `@example/core` (default)
- `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts` → `@example/sdk-tooling` (condition c takes precedence over b)
- `sdk/src/payments/v2/generated/models/refund_codec.py` → `@example/payments` (condition a takes precedence over c/d/e)

## References
Consult a linked note when applicable to the current path.

[Condition-Team Mapping](references/condition-team-mapping.md) - Explicit condition-to-team assignments
[Condition Evaluation Order](references/condition-priority.md) - Hierarchy and precedence rules


## File references/condition-priority.md

---
name: condition-priority
description: Evaluation order and precedence rules
---
## Condition Evaluation Order
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments/` → assign `@example/payments`
2. If condition a is false, check if the path starts with `sdk/tests/` → assign `@example/quality`
3. If conditions a and b are false, check for `generated`, `v2`, or `models` in any directory → assign `@example/sdk-tooling`
4. Default to `@example/core` if no conditions match.

### Examples
- `sdk/src/payments/file.py` → condition a applies
- `sdk/tests/models/file.py` → condition b applies (overrides c/d/e)
- `sdk/src/v2/file.py` → condition d applies (if condition a is false)

## File references/condition-team-mapping.md

---
name: condition-team-mapping
description: Maps evaluation conditions to team labels
---
| Condition | Team Assignment |
|----------|----------------|
| a (payments dir after sdk/src or tests) | @example/payments |
| b (path starts with sdk/tests/) | @example/quality |
| c/d/e (generated/v2/models in path) | @example/sdk-tooling |
| Default | @example/core |

