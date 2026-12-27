# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → `@example/payments`
2. If not, check if the path starts with `sdk/tests/` → `@example/core`
3. If not, check for any directory component being `generated`, `v2`, or `models` at any depth → `@example/sdk-tooling` for `generated`, `@example/core` for `v2`/`models`
4. If the filename ends with `.py` → `@example/sdk-tooling`
5. Default: `@example/core` (for all other cases)

## Repository Evidence
Use observations from this repository to guide the choice.

Evaluate the path against these conditions in order:

1. **a**: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` → `@example/payments`
2. **b**: The path starts with `sdk/tests/` → `@example/core`
3. **c**: A directory component is exactly `generated` → `@example/sdk-tooling`
4. **d**: A directory component is exactly `v2` → `@example/core`
5. **e**: A directory component is exactly `models` → `@example/core`
6. **f**: The filename ends with `.py` → `@example/sdk-tooling`

If none apply, use the default: `@example/core` (for all other cases). Note: `generated/models/file.py` satisfies both c and e but not `generated_models/file.py`.

## References
Consult a linked note when applicable to the current path.

[Path Interpretation Rules](references/path-interpretation.md) for detailed directory hierarchy checks and condition prioritization.


## File references/path-interpretation.md

## Path Interpretation Rules

### Condition a
Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. Example: `sdk/src/payments/` satisfies a.

### Condition b
Path must start with `sdk/tests/`.

### Condition c/d/e
Check if any directory component is `generated`, `v2`, or `models` at any depth.

### Priority
Evaluate conditions in order: a → b → c/d/e → default.

