# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and filename rules using a prioritized condition evaluation.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/core`.
2. If not, check if the directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, assign to `@example/payments`.
3. If not, check if any directory component is `generated` (condition c), `v2` (condition d), `models` (condition e), or the filename ends with `.py` (condition f). Assign based on the first matching condition.
4. If none of the above, default to `@example/core`.

## Retrieved Lessons
- **CO-co09-h18**: Assigns `sdk/tests/payments/...` to `@example/payments`.
- **CO-co09-h20**: Uses path-based rules for `sdk/src/payments/v2/generated/models/refund.py`.

## Execution Checklist
- **Check path starts with `sdk/tests/`**: Yes → `@example/core`.
- **Check directory after `sdk/src/` or `sdk/tests/` is `payments`**: No (directory is `orders`).
- **Check for `generated`, `v2`, `models`, or `.py`**: `v2` is present → `@example/core` (condition d).
- **Default**: `@example/core`.

## Cautions
- Conditions are evaluated in strict priority order: `sdk/tests/` > `payments` > `generated` > `v2` > `models` > `.py`.
- `generated` directories override all except `sdk/tests/`.
- Ensure conditions are evaluated in order; prioritize `sdk/tests/` first.
- The path `sdk/tests/orders/v2/...` meets condition b and d, but condition b takes precedence.

Current observations and environment feedback always override this skill.