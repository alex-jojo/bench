# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path based on directory structure and filename rules using a prioritized condition evaluation.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b) - if true, assign to `@example/payments`
2. If not, check if the directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a) - if true, assign to `@example/payments`
3. If not, check for any directory component that is `generated` (condition c), `v2` (condition d), or `models` (condition e) - if true, assign to corresponding team
4. If none of the above, default to `@example/core`

## Retrieved Lessons
- CO-co09-h18: `sdk/tests/payments/...` → `@example/payments`
- CO-co09-h13: `sdk/src/payments/...` → `@example/payments`
- path-based-team-assignment: `sdk/tests/...` → `@example/core` if no higher-priority conditions apply

## Execution Checklist
1. Check if path starts with `sdk/tests/`:
   - If yes → assign to `@example/payments`
   - If no → proceed to next check
2. Check if directory after `sdk/src/` or `sdk/tests/` is `payments`:
   - If yes → assign to `@example/payments`
   - If no → proceed to next check
3. Check for any directory component that is `generated`, `v2`, or `models`:
   - If `generated` → assign to `@example/quality`
   - If `v2` → assign to `@example/core`
   - If `models` → assign to `@example/sdk-tooling`
   - If none → proceed to next check
4. If none of the above → assign to `@example/core`

## Cautions
- Conditions must be evaluated in order of priority: `sdk/tests/` > `payments` directory > `generated` > `v2` > `models` > `.py`
- `generated` directories override all except `sdk/tests/`
- Filename extensions (like `.py`) only affect condition f
- The path `sdk/tests/payments/v1/custom/models/test_refund.py` satisfies condition b (starts with `sdk/tests/`) and condition a (directory after `sdk/tests/` is `payments`), but condition b takes precedence