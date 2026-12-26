

## Condition Evaluation Order
1. **Condition A**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`.
2. **Condition B**: If the path starts with `sdk/tests/` but does not meet Condition A, assign `@example/quality`.
3. **Condition C**: If any directory component is `generated`, `v2`, or `models` (at any depth), assign `@example/sdk-tooling`.
4. **Default**: Assign `@example/core` if none of the above apply.

## Priority Rule
Always evaluate Condition A first. Only proceed to Condition B if Condition A is explicitly false. Do not allow later conditions to override Condition A.

## Critical Priority Rule
If Condition A is true (payments directory), ignore all other path components including `v2`/`generated`/`models`. The module is determined solely by the immediate `payments` directory match.
