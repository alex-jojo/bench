# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a**: Split the path into components. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to @example/payments. Example: `sdk/src/payments/utils.py` → payments team.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign to @example/quality. Example: `sdk/tests/payments/test_utils.py` → quality team.
3. **Check conditions c/d/e**: Scan all directory components for `generated`, `v2`, or `models` (at any depth). If found, assign to @example/sdk-tooling. Example: `generated/models/file.py` → tooling team.
4. **Default**: If none of the above, assign to @example/core. Example: `utils.py` → core team.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Prioritization
- **Condition a (payments directory)**: Always evaluated first for paths starting with `sdk/src/` or `sdk/tests/`. Nested directories like `v2` or `generated` do not override this rule.
- **Condition b (tests prefix)**: Directly maps to @example/quality. Example: `sdk/tests/` prefix → quality team.
- **Conditions c/d/e (generated/v2/models)**: Priority rules ensure directory structure overrides filename patterns. Example: `generated/models/file.py` → tooling team.
- **Default**: When none of the conditions apply, use @example/core as fallback. Example: `utils.py` → core team.

### Condition-to-Team Mapping
- **Condition a**: `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments
- **Condition b**: `sdk/tests/` prefix → @example/quality
- **Conditions c/d/e**: `generated`, `v2`, or `models` directories → @example/sdk-tooling
- **Default**: All other paths → @example/core

## References
Consult a linked note when applicable to the current path.

[Routing Logic](references/routing-logic.md) - Detailed analysis of condition evaluation order, directory checks, and team mappings


## File references/routing-logic.md

## Routing Logic

### Condition Evaluation Order
1. **Condition a**: Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. Example: `sdk/src/payments/` → payments team.
2. **Condition b**: If not, check if the path starts with `sdk/tests/`. Example: `sdk/tests/` → quality team.
3. **Conditions c/d/e**: If not, scan all directory components for `generated`, `v2`, or `models` (at any depth). Example: `generated/models/file.py` → tooling team.
4. **Default**: If none apply, assign to @example/core. Example: `utils.py` → core team.

### Priority Rules
- Directory structure conditions (a/c/d/e) always override filename patterns (f).
- Recursive directory checks ensure nested directories like `models` in `orders/v1/models` are detected.
- The default team (@example/core) ensures consistent routing for unclassified paths.

