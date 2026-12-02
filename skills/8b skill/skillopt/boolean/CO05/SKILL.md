

## Condition Evaluation Rules
1. Check if path starts with `sdk/tests/` → label @example/quality
2. Check if directory after `sdk/src/` or `sdk/tests/` is exactly `payments` → label @example/payments
3. Check for `generated`, `v2`, or `models` directories → label @example/sdk-tooling
4. Default: @example/core

## Priority Rules
- Evaluate conditions in numerical order
- Payment-related paths (rule 2) override all other conditions
- Default label only applies when all conditions are false
