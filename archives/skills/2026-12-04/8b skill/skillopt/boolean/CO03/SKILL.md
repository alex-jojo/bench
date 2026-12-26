

## Condition a
Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. For paths like `sdk/src/payments/` or `sdk/tests/payments/`, this directory is the immediate parent of the file. This takes precedence over other conditions.

## Keyword Specific Rules
- Any occurrence of 'models' in path → '@example/core'
- Any occurrence of 'generated' in path → '@example/sdk-tooling'
- Any occurrence of 'v2' in path → '@example/core'

## Condition Priority Fix
1. Check if path starts with 'sdk/src/payments/' or 'sdk/tests/payments/' (exact match for the directory immediately after sdk/src or sdk/tests)
2. Check for 'models' directory at any depth (condition e)
3. Check for 'generated' directory at any depth (condition c)
4. Check for 'v2' directory at any depth (condition d)
5. Check if path starts with 'sdk/tests/' (condition b)
6. Default to '@example/core' if all else fails

### Path Component Rules
3. If path starts with `sdk/tests/`, assign to @example/quality
