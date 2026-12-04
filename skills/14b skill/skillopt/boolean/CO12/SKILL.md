

## Condition Priority Order
1. If any directory component is `generated`, `v2`, or `models` **and** filename ends with `.py` → @example/sdk-tooling
2. If directory immediately after `sdk/src/` or `sdk/tests/` is `payments` → @example/payments
3. If path starts with `sdk/tests/` → @example/quality
4. Default → @example/core

## Filename Extension Rule
Only files ending with `.py` trigger the `@example/sdk-tooling` team, even if they contain `generated`, `v2`, or `models` directories.

## Ownership Assignment Rules

1. **Payments Team**: Assign `@example/payments` if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` AND the filename does not end with `.py`.
2. **SDK Tooling**: Assign `@example/sdk-tooling` if the path starts with `sdk/tests/` but does not contain `payments` in the directory structure.
3. **Core Team**: Assign `@example/core` if any directory component (at any depth) contains `generated`, `v2`, or `models` AND the path starts with `sdk/tests/`.
4. **Quality Team**: Assign `@example/quality` as a fallback when no other conditions match.

### Priority Order
- Payments checks (with filename filter) take precedence over all other conditions.
- SDK tooling applies only to `sdk/tests/` paths not under `payments`.
- Core team condition requires both `sdk/tests/` prefix and presence of `generated`, `v2`, or `models` at any directory depth.
- Quality team is the final fallback.
