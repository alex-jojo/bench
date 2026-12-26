---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: Verify if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. This directly maps to `@example/payments`.
2. **Check condition b next**: If the path starts with `sdk/tests/`, select `@example/quality` immediately, overriding deeper directories like `generated` or `v2`.
3. **Evaluate c/d/e**: Check for `generated`, `v2`, or `models` directories at any depth. If found, select `@example/sdk-tooling`.
4. **Default**: If none apply, select `@example/core`.

**Filename Check**: Verify the filename ends with `.py` (condition f) as a final validation step.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Evaluation Checklist
1. Split the path into components and scan **all directories** for 'generated', 'v2', or 'models' (condition 3). These keywords at any depth trigger this condition.
2. Check conditions in order: a → b → (c/d/e). If any condition is true, use its mapped team immediately.
3. Only use the default (@example/core) if **all** conditions (a, b, c/d/e) are false.

### Condition-to-Team Mapping
- **Condition a** (payments directory): `@example/payments`
- **Condition b** (sdk/tests/ path): `@example/quality`
- **Condition c/d/e** (generated/v2/models): `@example/sdk-tooling`
- **Default** (filename ends with `.py`): `@example/core`

### Success Patterns
- Paths like `sdk/src/payments/...` or `sdk/tests/payments/...` always map to `@example/payments`, ignoring deeper directories.
- Paths starting with `sdk/tests/` (e.g., `sdk/tests/orders/file.py`) select `@example/quality` regardless of other conditions.
- Paths with `generated`, `v2`, or `models` (e.g., `sdk/src/models/data.py`) go to `@example/sdk-tooling`.
- Filename `.py` validation ensures consistency for unclassified paths.

## References
Consult a linked note when applicable to the current path.


## References

### Condition Priority Guide
Condition Priority Guide