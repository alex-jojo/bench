

## Routing Decision Rules

Evaluate these conditions in order:
1. **Condition A**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → assign `@example/payments`
2. **Condition B**: If the path starts with `sdk/tests/` → assign `@example/quality`
3. **Condition C**: If any directory component contains `generated`/`v2`/`models` **and** filename ends with `.py` → assign `@example/sdk-tooling`

**Default**: If none apply → assign `@example/core`

## Condition Evaluation Order
Evaluate conditions in strict order: 1) condition a, 2) condition b, 3) (c OR d OR e) AND f. Stop at the first true condition.

## Condition a Priority
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, **always select** `@example/payments` regardless of other path components.

## Filename Extension Handling
The filename extension (.py, .ts, etc.) only affects condition 3 (c OR d OR e) AND f. It does not override earlier conditions.
