# Path Ownership Evaluation for CODEOWNERS

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership of a file path in a monorepo using a strict hierarchical evaluation of path conditions.

## Possible Strategies
Evaluate path components in the following priority order:
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If neither, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. If none of the above, check if the filename ends with `.py` (condition f)
5. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **CO-co06-h01**: When condition a is true (path starts with `sdk/src/payments/` or `sdk/tests/payments/`), the team is always `@example/payments`, regardless of deeper directories like `v2` or `models`.
- **hierarchical-path-evaluation**: Condition a takes precedence over all other conditions. If a path satisfies condition a, no further checks are needed.
- **CO-co06-h09**: Confirmed that `sdk/tests/payments/...` paths map to `@example/payments` even with deeper directories like `v2` and `models`.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes, assign `@example/payments` immediately (no further checks needed).
   - If no, proceed to next step.
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes, assign `@example/core` (unless condition a was already true).
   - If no, proceed to next step.
3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?
   - If all three (`generated`, `v2`, and `models`) are present, assign `@example/core`.
   - If only one or two are present, assign `@example/sdk-tooling`.
   - If none are present, proceed to next step.
4. **Check condition f**: Does the filename end with `.py`?
   - If yes, assign `@example/sdk-tooling`.
   - If no, proceed to final step.
5. **Default**: Assign `@example/core`.

## Cautions
- Do not assume that `sdk/tests/` paths automatically map to `@example/quality` without checking earlier conditions.
- Avoid conflating directory depth with condition priority (e.g., `models` in a deeper directory still satisfies condition e).
- Ensure that `.py` files (condition f) are only considered if no higher-priority conditions apply.
- Conflicting examples like CO-co06-h14 (where `v2`/`models` under `payments` mapped to `@example/quality`) may indicate exceptions, but the explicit rule is to prioritize condition a when it applies.

Current observations and environment feedback always override this skill.