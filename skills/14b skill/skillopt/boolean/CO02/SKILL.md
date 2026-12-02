

## Condition Evaluation Order
1. **Check condition a first**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments` and stop evaluation.
2. **Check (c OR d OR e) next**: If any directory component is `generated`, `v2`, or `models` at any depth, assign `@example/sdk-tooling` and stop evaluation.
3. **Check condition b**: If the path starts with `sdk/tests/`, assign `@example/quality` and stop evaluation.
4. **Default**: If none of the above apply, assign `@example/core`.

## Critical Rule: Condition a Supersedes All
Even if a path contains `generated`, `v2`, or `models` directories, **condition a takes precedence** if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.

## Condition-to-Label Mapping
1. If condition a is true → `@example/payments`
2. If (c OR d OR e) is true → `@example/sdk-tooling`
3. If condition b is true → `@example/quality`
4. Default → `@example/core`

## File Extension Note
- File extensions like `.py` or `.ts` do not directly influence team ownership determinations in these patterns
