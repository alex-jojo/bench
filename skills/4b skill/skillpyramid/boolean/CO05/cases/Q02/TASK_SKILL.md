# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for file paths under sdk/tests/ using standardized path analysis rules.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b)
2. If not, check for directory components matching `v2` (condition d)
3. If not, check for directory components matching `generated` (condition c)
4. If none apply, default to `@example/core`

## Retrieved Lessons
- CO-co05-h13: Test files under `sdk/tests/` are assigned to @example/quality
- CO-co05-h06: Use path structure analysis for team assignment
- CO-co05-h02: Apply strict condition priority order (b > d > c)

## Execution Checklist
- Check if path starts with `sdk/tests/` (condition b)
- If true, assign to @example/quality
- If false, check if path contains `v2` directory (condition d)
- If true, assign to @example/sdk-tooling
- If false, check if path contains `generated` directory (condition c)
- If true, assign to @example/sdk-tooling
- If none apply, default to @example/core

## Cautions
- Conditions must be evaluated in strict priority order (b > d > c)
- `generated` and `models` directories do not override condition b
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met
- Current observations and environment feedback always override this skill