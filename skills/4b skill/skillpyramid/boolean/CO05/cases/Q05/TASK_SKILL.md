# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on directory structure and filename rules with prioritized condition checks.

## Possible Strategies
1. Check if the path meets condition a (payments directory after sdk/src/ or sdk/tests/)
2. If not, check condition b (path starts with sdk/tests/)
3. If not, check condition c (contains directory generated)
4. If not, check condition d (contains directory v2)
5. If not, check condition e (contains directory models)
6. If none apply, use default team

## Retrieved Lessons
- Conditions must be evaluated in strict priority order (a > b > c > d > e > default)
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met

## Execution Checklist
- Check if path starts with "sdk/src/payments/" (condition a)
- If true, assign to @example/payments
- If false, check if path starts with "sdk/tests/" (condition b)
- If true, assign to @example/quality
- If false, check if path contains "generated" directory (condition c)
- If true, assign to @example/sdk-tooling
- If false, check if path contains "v2" directory (condition d)
- If true, assign to @example/core
- If false, check if path contains "models" directory (condition e)
- If true, assign to @example/core
- If none apply, assign to @example/core (default)

## Cautions
- Conditions must be checked in strict order
- Directory components can appear at any depth
- Filename extensions (e.g., .ts) only affect condition f
- Current observations and environment feedback always override this skill