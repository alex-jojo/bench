

### Ordered Decision Rules
**Condition Evaluation Order**:
1. If `a` is true → Label: `@example/payments`
2. If `b` is true AND path contains `generated`, `v2`, or `models` (b AND (c OR d OR e)) → Label: `@example/payments`
3. If any of `c`, `d`, or `e` is true → Label: `@example/quality`
4. If `b` is true → Label: `@example/sdk-tooling`
5. Default → Label: `@example/quality`

**Fact Definitions**:
- a: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
- b: The path starts with `sdk/tests/`.
- c: A directory component is exactly `generated`.
- d: A directory component is exactly `v2`.
- e: A directory component is exactly `models`.

### Condition Definitions
- a = (path contains 'sdk/src/payments/' or 'sdk/tests/payments/') as immediate subdirectory
- b = (path starts with 'sdk/tests/')
- c = (any directory component in path is exactly 'generated')
- d = (any directory component in path is exactly 'v2')
- e = (any directory component in path is exactly 'models')
