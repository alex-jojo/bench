

## Condition Evaluation Order
1. **First check**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), assign `@example/payments` immediately and ignore all other conditions and filename details.
2. **Second check**: If the path starts with `sdk/tests/` (condition b), assign `@example/quality`.
3. **Third check**: If any directory component is `generated` (c), `v2` (d), or `models` (e), assign `@example/sdk-tooling`.
4. **Default**: Assign `@example/core` if none of the above apply.

## Critical Clarification
When evaluating condition a, ignore: 
- The filename
- The file's business purpose
- Any later directory named `payments` in the path

### Special Notes
- `generated`, `v2`, and `models` can appear at any depth in the path
- File extensions take precedence over directory structure when conflicting
- `sdk/tests/` paths override `sdk/src/` structure for quality team
- `sdk/src/payments/` paths directly map to payments regardless of deeper components

### Example Scenarios
- `sdk/tests/payments/v1/test_refund.py` → @example/quality
- `sdk/src/payments/v2/generated/codecs/dispatch_codec.py` → @example/payments
- `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` → @example/sdk-tooling
- `sdk/tests/payments/v2/custom/models/test_refund.py` → @example/sdk-tooling
- `sdk/src/orders/v1/custom/models/dispatch.ts` → @example/quality
