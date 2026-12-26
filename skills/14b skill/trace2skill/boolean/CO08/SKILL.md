# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
1. Split the path on `/` and identify the directory immediately after `sdk/src/` or `sdk/tests/`.
2. If this directory is exactly `payments` (condition a) → assign to @example/payments and stop evaluation.
3. If the path starts with `sdk/tests/` (condition b) → assign to @example/quality.
4. If neither a nor b apply, search the entire path for any directory component matching `generated`, `v2`, or `models` (conditions c/d/e) → assign to @example/sdk-tooling.
5. If none of the above conditions apply, use the default team @example/core.

## Repository Evidence
Use observations from this repository to guide the choice.

- `sdk/tests/payments/transaction_test.py` → @example/payments (condition a overrides .py)
- `sdk/src/payments/models/file.py` → @example/payments (condition a takes precedence over c/d/e)
- `generated/models/file.py` → @example/sdk-tooling (condition c/d/e applies when no earlier condition matches)
- `sdk/src/orders/file.txt` → @example/core (no conditions match)
- `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` → @example/payments (condition a overrides nested generated/v2)
- `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` → @example/quality (condition b applies despite generated directory)

## References
Consult a linked note when applicable to the current path.

[Condition Evaluation Examples](references/condition-evaluation.md) - Detailed path examples and priority rules


## File references/condition-evaluation.md

# Condition Evaluation Examples

## Priority Hierarchy
- **Condition a**: `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments (highest priority)
- **Condition b**: `sdk/tests/` (any depth) → @example/quality
- **Conditions c/d/e**: Any `generated`, `v2`, or `models` directory at any depth → @example/sdk-tooling
- **Default**: No matching conditions → @example/core

## Examples
- `sdk/src/payments/models/file.py` → @example/payments (condition a applies)
- `generated/models/file.py` → @example/sdk-tooling (condition c/d/e applies)
- `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` → @example/payments (condition a overrides nested directories)
- `sdk/src/orders/file.txt` → @example/core (default applies)
- `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py` → @example/quality (condition b applies)

## Common Pitfalls
- Misapplying `.py` files to @example/core unless all higher conditions fail
- Incorrectly overriding condition a with `models` directories

