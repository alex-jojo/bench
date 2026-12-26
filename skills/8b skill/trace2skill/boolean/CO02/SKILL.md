# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

Evaluate the path against these ordered conditions:
1. **Condition a**: Directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`).
2. **Condition b**: Path starts with `sdk/tests/`.
3. **Condition (c/d/e)**: Any directory component is exactly `generated`, `v2`, or `models` at any depth (e.g., `generated/models/file.py` satisfies both c and e).
4. **Default**: If none match, use `@example/sdk-tooling` (triggered by unclassified paths or non-special markers).

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Mapping
- **a** (payments directory): `@example/payments`
- **b** (sdk/tests/ prefix): `@example/quality`
- **c/d/e** (generated/v2/models directories): `@example/core` or `@example/sdk-tooling` (see below)
- **Default**: `@example/sdk-tooling`

### Priority Rules
1. **Condition a** always evaluates first, overriding other conditions.
2. **Condition b** applies only if a is false.
3. **Conditions c/d/e** apply only if a/b are false.
4. **Filename extensions** (e.g., `.py`) are never used for team selection.

### Examples
- `sdk/src/payments/` → @example/payments (a)
- `sdk/tests/payments/` → @example/quality (b)
- `sdk/src/models/` → @example/core (e)
- `sdk/tests/generated/` → @example/core (c)
- `sdk/src/payments/utils.py` → @example/sdk-tooling (default)

## References
Consult a linked note when applicable to the current path.


## References

- [Condition Evaluation Guide](references/condition-evaluation.md): Detailed rules for determining condition precedence and team ownership

## File references/condition-evaluation.md

## Condition Evaluation Rules
1. **Check condition a first**: If the path contains `sdk/src/payments/` or `sdk/tests/payments/`, assign to @example/payments.
2. **Check condition b next**: If the path starts with `sdk/tests/` but doesn't match a, assign to @example/quality.
3. **Check conditions c/d/e**: If any directory component is `generated`, `v2`, or `models` at any depth, assign to @example/core.
4. **Default**: If none match, use `@example/sdk-tooling` for unclassified paths.

