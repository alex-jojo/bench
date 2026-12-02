# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check conditions c/d/e**: If any directory component is `generated`, `v2`, or `models` at any depth, assign to `@example/sdk-tooling`.
4. **Check condition f**: If the filename ends with `.py` and no other conditions apply, assign to `@example/core` (default).

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Order
- **Condition a** (payments directory) is evaluated **before** condition b (sdk/tests/).
- **Condition b** is evaluated **before** conditions c/d/e (generated/v2/models).
- **Condition f** (filename) is the **last** check, only applying if no other conditions match.

### Team Mapping
- a (payments directory): `@example/payments`
- b (tests path): `@example/quality`
- c/d/e (generated/v2/models): `@example/sdk-tooling`
- Default (filename ends with `.py`): `@example/core`

### Examples
- `sdk/tests/payments/test_utils.py` → `@example/quality` (b)
- `sdk/src/payments/transaction.py` → `@example/payments` (a)
- `generated/models/schema.py` → `@example/sdk-tooling` (c/e)
- `sdk/src/utils.py` → `@example/core` (f)

## References
Consult a linked note when applicable to the current path.


## References

## References
- [Condition Evaluation Guide](references/condition-evaluation.md): Detailed rules, examples, and team mapping logic

## File references/condition-evaluation.md

## Condition Evaluation Guide
1. **Priority Order**: a → b → c/d/e → f
2. **Condition a**: Immediate `payments` subdir of `sdk/src/` or `sdk/tests/` → `@example/payments`
3. **Condition b**: Path starts with `sdk/tests/` → `@example/quality`
4. **Conditions c/d/e**: Any directory component is `generated`, `v2`, or `models` at any depth → `@example/sdk-tooling`
5. **Condition f**: Filename ends with `.py` (last check) → `@example/core`

**Example**: `sdk/src/payments/v2/models/file.py` → `@example/payments` (a overrides d/e)

