# File Path to Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating directory structure and filename against prioritized conditions to select the correct team from [@example/payments, @example/quality, @example/sdk-tooling, @example/core].

## Possible Strategies
1. Check if the path contains a `payments` directory immediately after `sdk/src/` or `sdk/tests/` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If neither, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to `@example/core` if none of the above conditions apply

## Retrieved Lessons
- **condition-to-team-mapping**: Uses prioritized conditions (a > b > c/d/e) with a default option. Generated directories (`generated`) and versioning directories (`v2`) are treated as separate conditions, not overlapping with `payments`.

## Execution Checklist
- Check if path contains `payments` directory immediately after `sdk/src/` or `sdk/tests/`:
  - For path `sdk/src/payments/v2/generated/models/refund.ts`, this condition is satisfied
- Verify no higher-priority conditions apply:
  - Path does not start with `sdk/tests/` (condition b fails)
  - No need to check lower-priority conditions (c/d/e) due to condition a match
- Select team based on first true condition:
  - Assign to `@example/payments` as condition a is satisfied

## Cautions
- Assumes directory structure follows standard patterns; may need adjustment for non-standard repository layouts
- Conditions are evaluated in strict order: a → b → c/d/e
- The filename suffix (e.g., `.ts`) is only relevant for condition b (`.py` files under `sdk/tests/`)

Current observations and environment feedback always override this skill.