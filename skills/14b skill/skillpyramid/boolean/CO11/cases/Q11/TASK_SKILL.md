# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify files into code ownership teams based on directory structure and metadata patterns

## Possible Strategies
Evaluate path components in prioritized order:
1. Check for `payments` module under `sdk/src/` or `sdk/tests/`
2. Check if path starts with `sdk/tests/`
3. Check for `generated`, `v2`, or `models` directories
4. Check if file ends with `.py`
5. Default to `@example/core`

## Retrieved Lessons
- From CO-co11-h05: Test files under `sdk/tests/` should be assigned to `@example/quality` (confirmed in trajectory H05)
- From hierarchical-path-to-team-assignment: Conditions must be evaluated in strict priority order (a > b > c/d/e > f)
- From CO-co11-h10: Paths starting with `sdk/tests/` map to `@example/quality` (confirmed in trajectory H10)

## Execution Checklist
1. Split file path on `/` and identify components
2. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
   - If true: Assign `@example/payments`
3. Check if path starts with `sdk/tests/` (condition b)
   - If true: Assign `@example/quality`
4. Check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e)
   - If true: Assign `@example/sdk-tooling`
5. Check if filename ends with `.py` (condition f)
   - If true: Assign `@example/core`
6. If no conditions match: Assign `@example/core`

## Cautions
- Strictly follow condition evaluation order - higher priority conditions override lower ones
- `@example/core` is the fallback only when no other conditions match
- `payments` module check (condition a) only applies to immediate directory after `sdk/src/` or `sdk/tests/`, not nested directories
- `generated`, `v2`, or `models` can appear at any depth in the path

Current observations and environment feedback always override this skill.