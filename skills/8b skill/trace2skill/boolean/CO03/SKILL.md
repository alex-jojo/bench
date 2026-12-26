# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Split the path into components. 
2. **Check condition a first**: If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to @example/payments.
3. **Check condition b next**: If path starts with `sdk/tests/` (but condition a failed), assign to @example/quality.
4. **Check conditions c/d/e**: If any directory is `generated`, `v2`, or `models` at any depth, assign to @example/sdk-tooling.
5. **Default**: If all conditions fail, assign to @example/core.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Evaluation
1. **Condition a**: `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments
2. **Condition b**: `sdk/tests/` (excluding paths matching a) → @example/quality
3. **Conditions c/d/e**: Any `generated`, `v2`, or `models` directory at any depth → @example/sdk-tooling
4. **Default**: If none apply → @example/core

### Key Examples
- `sdk/tests/payments/v2/models/test.py` → @example/payments (condition a overrides c/d/e)
- `sdk/tests/utils.py` → @example/quality (condition b)
- `sdk/src/generated/codecs.py` → @example/payments (default rule)
- `sdk/tests/v2/models/test.py` → @example/sdk-tooling (condition c/d/e)

## References
Consult a linked note when applicable to the current path.


## References

- [Condition-to-Team Mapping](references/condition-mapping.md)
- [Classification Examples](references/classification-evidence.md)

## File references/classification-evidence.md

### Directory Classification Examples
- `sdk/src/payments/` → @example/payments (condition a)
- `sdk/tests/v2/models/test.py` → @example/sdk-tooling (condition c/d/e)
- `sdk/tests/utils.py` → @example/quality (condition b)
- `sdk/src/generated/codecs.py` → @example/payments (default rule)
- `sdk/tests/payments/v2/models/test.py` → @example/payments (condition a overrides c/d/e)

## File references/condition-mapping.md

## Condition-to-Team Mapping

| Condition | Team | Notes |
|----------|------|-------|
| a (payments directory) | @example/payments | Direct ownership for SDK payment logic |
| b (sdk/tests path) | @example/quality | Test files default to quality team |
| c/d/e (generated/v2/models) | @example/sdk-tooling | Code generation tools, core SDK, shared models |
| Default | @example/core | Fallback for unclassified paths |

**Evaluation Order**: a → b → c/d/e → default

