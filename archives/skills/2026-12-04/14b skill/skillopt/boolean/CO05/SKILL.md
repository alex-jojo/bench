

## Condition Evaluation Order
1. **Condition A**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
2. **Condition B**: If the path starts with `sdk/tests/`, assign `@example/sdk-tooling`.
3. **Condition C**: If any directory component is `generated` OR `v2` OR `models` AND filename ends with `.py`, assign `@example/quality`.
4. **Default**: If none match, assign `@example/core`.

## Critical Rule: Evaluation Priority
Conditions must be evaluated in strict numerical order (1 → 2 → 3). The first matching condition determines the label, even if later conditions also match.

## Special Notes
- Directory matches for `generated`, `v2`, and `models` can occur at any depth
- File extension check is independent of directory structure
- `@example/sdk-tooling` takes precedence over `@example/core` when multiple conditions match

## Condition-to-Label Mapping
If condition **a** is true (directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), the team is **@example/payments**. This takes precedence over all other conditions.
