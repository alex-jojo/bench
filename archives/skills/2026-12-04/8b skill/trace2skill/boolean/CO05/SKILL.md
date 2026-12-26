# Complete skill directory

## File SKILL.md

---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. **Check condition a first**: If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` (overrides all other conditions). Verify the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
2. **Check condition b next**: If path starts with `sdk/tests/` (but not covered by condition a), assign to `@example/quality`.
3. **Check conditions c/d/e**: If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/sdk-tooling`.
4. **Default**: If none apply, assign to `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Precedence
- `sdk/src/payments/file.py` → @example/payments (condition a)
- `sdk/tests/unit_test.py` → @example/quality (condition b)
- `sdk/src/generated/models/file.py` → @example/sdk-tooling (conditions c/e)
- `sdk/src/utils.py` → @example/core (default)

⚠️ **Critical Rules**:
1. Condition a takes precedence over all others for paths starting with `sdk/src/payments` or `sdk/tests/payments`.
2. Exact directory matches required (e.g., `v2` vs `v1`, `models` vs `model`).
3. Deeper directories like `generated` or `models` do not override condition a.

## References
- [classification-prioritization.md](references/classification-prioritization.md): Resolves ties by prioritizing immediate directory checks over nested ones.
- [condition-evaluation.md](references/condition-evaluation.md): Systematic rules for condition checks and default fallback.

- [versioned-components.md](references/versioned-components.md): Understand how versioned directories like `v2` indicate SDK tooling ownership


## File references/classification-prioritization.md

## Classification Prioritization
When multiple conditions apply, resolve ties by:
1. Checking the immediate directory after `sdk/src/` or `sdk/tests/` for `payments` (condition 'a')
2. Verifying `sdk/tests/` prefix (condition 'b')
3. Evaluating nested `generated`, `v2`, or `models` directories (conditions 'c', 'd', 'e')

This order prevents misclassification when paths contain nested directories like `generated/models/file.py`.

## File references/condition-evaluation.md

## Condition Evaluation Rules
- Check conditions in order: **a** → **b** → **c/d/e**
- For **c/d/e**: any directory component (at any depth) matches
- Example: `generated/models/file.py` matches both **c** and **e**
- Default team: `@example/sdk-tooling` when no conditions match

## File references/versioned-components.md

## Versioned Directories

Paths containing `v2` directories (e.g., `sdk/src/v2/...`) always belong to @example/sdk-tooling. These directories indicate infrastructure changes, API versioning, or tooling improvements requiring specialized SDK maintenance.

