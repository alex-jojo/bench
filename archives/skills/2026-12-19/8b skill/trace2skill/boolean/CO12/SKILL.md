# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: If the path begins with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`. 2. **Check condition b next**: If the path starts with `sdk/tests/`, assign to `@example/quality`. 3. **Evaluate c/d/e last**: Scan all directories for `generated`, `v2`, or `models` at any depth. If found, assign to `@example/sdk-tooling`. 4. **Check condition f**: If none of the above apply, check if the filename ends with `.py`. If true, assign to `@example/core`. 5. **Default**: If all conditions fail, assign to `@example/sdk-tooling`.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Evaluation
1. **Priority order**: `a` (immediate `payments` directory) > `b` (prefix `sdk/tests/`) > `c/d/e` (any depth `generated`, `v2`, or `models`) > `f` (filename suffix `.py`). 2. **Directory scanning**: Always inspect all directory components for `generated`, `v2`, or `models` before evaluating path structure. 3. **Default team**: Python files (`.py`) and paths not matching any condition default to `@example/sdk-tooling`. 4. **Filename fallback**: Condition f overrides other conditions only when all prior checks fail. 5. **Examples**: `sdk/src/payments/v2/custom/file.py` → `@example/payments`, `sdk/tests/unit_tests/test_file.py` → `@example/quality`, `sdk/src/models/data.py` → `@example/sdk-tooling`, `sdk/src/file.py` → `@example/core`.

## References
Consult a linked note when applicable to the current path.


## References

### [references/condition-priority.md](references/condition-priority.md)

#### Condition Priority Rules
- Conditions are evaluated in this strict order: a → b → c/d/e → f
- 'v2' (condition d) must be checked after a and b
- Directory components for c/d/e appear at any depth in the path
- Use the first true condition in this sequence

This reference explains how to systematically apply the condition hierarchy.

## File references/condition-priority.md

# Condition Priority Rules

## Evaluation Order
- Conditions are evaluated in this strict order: `a` → `b` → `c/d/e` → `f`
- `v2` (condition d) is checked after `a` and `b`
- Directory components for `c/d/e` appear at any depth in the path
- Use the first true condition in this sequence

## Priority Rules
- Immediate directory checks (e.g., `sdk/src/payments/`) override deeper components
- `generated`, `v2`, and `models` directories take precedence over path prefixes and filename patterns
- Always verify directory components at all depths before evaluating path structure

