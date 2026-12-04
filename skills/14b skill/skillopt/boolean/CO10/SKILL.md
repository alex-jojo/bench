

## Condition Evaluation Order
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, assign `@example/payments`.
2. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
3. If conditions a and b are false, check if any directory component (at any depth) matches `generated`, `v2`, or `models` (conditions c/d/e). If true, assign `@example/sdk-tooling`.
4. If all conditions are false, default to `@example/core`.

## Directory Depth Clarification
For conditions c, d, and e (`generated`, `v2`, `models`), a matching directory component can appear at any depth in the path, not just immediately adjacent to the filename. For example:
- `sdk/src/orders/v2/generated/file.py` satisfies both d and c
- `sdk/tests/models/file.ts` satisfies e
- `orders/v2/generated/models/file.py` satisfies c, d, and e
