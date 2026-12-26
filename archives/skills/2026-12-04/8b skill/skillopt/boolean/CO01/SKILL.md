

## Condition Priority Rules
1. Specific team directories (e.g., 'sdk/tests/payments/') → '@example/payments'
2. 'generated', 'v2', or 'models' directories → '@example/sdk-tooling'
3. General test directories (e.g., 'sdk/tests/') → '@example/quality'
4. Default → '@example/core'

## Condition Evaluation Order
1. Check if path starts with `sdk/tests/payments/` → label '@example/payments'
2. Check if path starts with `sdk/src/payments/` → label '@example/payments'
3. Check for `generated`, `v2`, or `models` directories at any depth → label '@example/sdk-tooling'
4. Check if path starts with `sdk/tests/` but lacks 'payments' → label '@example/quality'
5. Default to '@example/core'

## Path Component Matching Rules
- For 'generated', 'v2', or 'models' directories: Match at any depth (e.g., `sdk/src/orders/v2/generated/models/file.py` satisfies all three).
- For 'sdk/tests/payments/' or 'sdk/src/payments/': Exact prefix match required.

## Directory Depth Specification
- 'generated', 'v2', or 'models' directories can appear at any depth in the path hierarchy. Example: `sdk/src/orders/v2/generated/models/file.py` satisfies all three conditions.
