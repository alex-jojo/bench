# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: Verify if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → `@example/payments`
2. **Check condition b next**: If path starts with `sdk/tests/` (but not `sdk/tests/payments/`) → `@example/quality`
3. **Check conditions c/d/e**: Scan all directory components for `generated`, `v2`, or `models` at any depth → `@example/sdk-tooling`
4. **Check condition f**: If filename ends with `.py` and no prior match → `@example/core`

## Repository Evidence
Use observations from this repository to guide the choice.

| Condition | Description | Team |
|----------|-------------|------|
| **a** | `sdk/src/payments/` or `sdk/tests/payments/` | `@example/payments` |
| **b** | `sdk/tests/` (excluding `sdk/tests/payments/`) | `@example/quality` |
| **c/d/e** | Any directory is `generated`, `v2`, or `models` | `@example/sdk-tooling` |
| **f** | `.py` file with no prior match | `@example/core` |

### Success Patterns
- `sdk/tests/payments/unit_tests.py` → condition a overrides b
- `generated/models/file.py` → condition c/d/e
- `sdk/src/utils/helpers.py` → condition f default

## References
Consult a linked note when applicable to the current path.


## References

- [Classification Rules](references/classification-rules.md)
- [Nested Directories](references/nested-directories.md)

## File references/classification-rules.md

## Path Interpretation Rules

### Conditions
1. **Condition a**: `sdk/src/payments/` or `sdk/tests/payments/` → `@example/payments`
2. **Condition b**: `sdk/tests/` (after checking condition a) → `@example/quality`
3. **Conditions c/d/e**: Any directory is `generated`, `v2`, or `models` → `@example/sdk-tooling`
4. **Condition f**: `.py` file with no prior match → `@example/core`

## File references/nested-directories.md

## Nested Directory Patterns

Check all directory components (e.g., `sdk/src/orders/v2/models.py` → [`sdk`, `src`, `orders`, `v2`, `models`, `models.py`]) for matches to `generated`, `v2`, or `models` at any depth.

