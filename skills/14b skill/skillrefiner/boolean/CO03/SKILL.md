---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository based on explicit priority rules.

## Routing Procedure
Evaluate path components in this strict order:
1. If path starts with `sdk/src/` and contains `v2` or `generated` (any depth), label `@example/payments` (overrides all other conditions)
2. If path starts with `sdk/tests/` and ends with `.py`, label `@example/quality` (overrides other test-related conditions)
3. If path contains `generated` or `v2` (any depth) AND ends with `.py`, label `@example/sdk-tooling`
4. If directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, label `@example/payments`
5. Default to `@example/core`

## Repository Evidence
- `sdk/src/payments/` and `sdk/tests/payments/` always map to @example/payments regardless of other components
- `generated`/`v2` in test directories (`sdk/tests/`) do not trigger @example/sdk-tooling
- `models/` directory alone does not determine team ownership

## References
See cluster analysis for priority rationale