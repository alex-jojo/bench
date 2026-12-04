---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository based on strict condition priority.

## Routing Procedure
Evaluate conditions in this strict sequence:
1. **Check condition a** first: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments` regardless of other conditions.
2. **Check for c/d/e/f** next: If any of these are true (generated, v2, models, or .py in filename), assign `@example/core`.
3. **Check condition b** last: If path starts with `sdk/tests/`, assign `@example/quality`.
4. **Default** to `@example/sdk-tooling` if none of the above apply.

## Repository Evidence
- `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments
- Paths with `generated/`, `v2/`, `models/`, or `.py` → @example/core
- Paths starting with `sdk/tests/` → @example/quality
- All other paths → @example/sdk-tooling

## References
- Condition a overrides all others when true.
- Condition b only applies if a and c/d/e/f are false.
- `@example/core` is reserved for generated/v2/models/.py patterns.
---
