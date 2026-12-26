---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, route to @example/payments.
2. **Check condition b next**: If the path starts with `sdk/tests/`, route to @example/quality.
3. **Check conditions c/d/e**: If any directory component is `generated`, `v2`, or `models` (at any depth), route to @example/sdk-tooling.
4. **Check condition f**: If the filename ends with `.py`, route to @example/sdk-tooling.
5. **Default to core**: If none match, use the filename extension or directory structure to infer team.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Mapping
- **a** (payments directory after `sdk/src/` or `sdk/tests/`) → @example/payments
- **b** (path starts with `sdk/tests/`) → @example/quality
- **c/d/e** (directories `generated`, `v2`, or `models` at any depth) → @example/sdk-tooling
- **f** (filename ends with `.py`) → @example/sdk-tooling
- **Default** → @example/core

### Critical Rules
- Conditions are evaluated in this exact order: a > b > c/d/e > f. Stop at the first true condition.
- For condition a, only check the immediate parent directory after `sdk/src/` or `sdk/tests/`.
- For conditions c/d/e, verify directory components at any depth.
- Filename rules (f) are secondary to directory checks.

### Validation Examples
- `sdk/tests/payments/v1/generated/models/refund.py` → @example/quality (condition b)
- `sdk/src/payments/v2/custom/models/dispatch.py` → @example/payments (condition a)
- `generated/models/file.py` → @example/sdk-tooling (condition c)
- `sdk/tests/nonmatching/path.py` → @example/core (default)

## References
Consult a linked note when applicable to the current path.
