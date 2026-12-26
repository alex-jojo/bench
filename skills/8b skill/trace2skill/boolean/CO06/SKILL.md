# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: Split the path into components. If the path starts with `sdk/src/` or `sdk/tests/`, verify the **immediately following directory is `payments`** (e.g., `sdk/src/payments/file.py` → @example/payments). 2. **Check condition b next**: If path starts with `sdk/tests/` and condition a is false, select @example/quality (e.g., `sdk/tests/unit_test.py`). 3. **Scan for generated/v2/models**: If neither a nor b applies, evaluate if any directory component is `generated`, `v2`, or `models` at any depth. 4. **Default to core**: If all conditions fail, assign to @example/core.

## Repository Evidence
Use observations from this repository to guide the choice.

| Condition | Team |
|----------|------|
| a (payments directory) | @example/payments |
| b (sdk/tests/) | @example/quality |
| c/d/e (generated/v2/models) | @example/core |
| Default | @example/sdk-tooling |

✅ Example: `sdk/src/payments/file.py` → @example/payments
❌ Example: `generated/models/file.py` → @example/core (not @example/sdk-tooling)

### Condition a Priority
For paths starting with `sdk/src/` or `sdk/tests/`, the directory immediately following the prefix (e.g., `payments` in `sdk/src/payments/`) determines ownership. This must be evaluated **before** considering deeper directories like `models`, `v2`, or `generated`. Secondary directories only influence ownership if condition a is not met.

### Directory Hierarchy Rule
Never let directories like `models`, `v1`, or `generated` override the primary module determination from condition a. The presence of these directories alone should not change the team assignment once condition a is satisfied.

## References
Consult a linked note when applicable to the current path.


## References

- [Condition-to-Team Mapping](references/condition-mapping.md): Details how each condition (a, b, c, d, e, f) maps to ownership teams

## File references/condition-mapping.md

## Condition-to-Team Mapping

1. **Condition a**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments
2. **Condition b**: Paths starting with `sdk/tests/` → @example/quality
3. **Condition c**: Any directory named `generated` → @example/core
4. **Condition d**: Any directory named `v2` → @example/payments
5. **Condition e**: Any directory named `models` → @example/core
6. **Condition f**: Files ending with `.py` → @example/sdk-tooling (unless overridden by earlier conditions)

*Note: Conditions are evaluated in order. Condition d takes precedence over default team assignments.*

