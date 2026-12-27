# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, assign `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
3. If not, check for any directory component being `generated` (c), `v2` (d), or `models` (e) at any depth. If found, assign `@example/sdk-tooling`.
4. If none of the above, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
5. Default to `@example/core` if no conditions are met.

## Repository Evidence
Use observations from this repository to guide the choice.

Evaluate conditions in this order:

1. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`
2. **Condition b**: If the path starts with `sdk/tests/`, assign `@example/quality`
3. **Condition c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign `@example/sdk-tooling`
4. **Condition f**: If the filename ends with `.py`, assign `@example/core`
5. **Default**: Assign `@example/core` for all other paths

## References
Consult a linked note when applicable to the current path.

[Condition Priority Guide](references/condition-priority.md)


## File references/condition-priority.md

## Condition Priority Guide

Conditions are evaluated in this order:
1. a: directory after `sdk/src/` or `sdk/tests/` is exactly `payments`
2. b: path starts with `sdk/tests/`
3. c, d, e: any directory component exactly `generated`, `v2`, or `models`
4. f: filename ends with `.py`
5. default: `@example/core`

Always check directories at all depths for c, d, e. For a, verify the immediate directory after `sdk/src/` or `sdk/tests/`.

