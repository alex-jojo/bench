

## Condition Evaluation Rules
1. Check if path starts with `sdk/tests/` → label @example/quality
2. Check if directory after `sdk/src/` or `sdk/tests/` is exactly `payments` → label @example/payments
3. Check for any occurrence of `generated`, `v2`, or `models` at any depth → label @example/sdk-tooling
4. Default: filename ends with `.py` → label @example/core

## Priority Rules
- Always evaluate conditions in this exact order
- Use first matching condition; do not skip or reorder checks
- For `generated`, `v2`, and `models`: scan all directory components (excluding filename) at any level of nesting
- Use regex pattern matching for directory components: `.*?(generated|v2|models).*?`
