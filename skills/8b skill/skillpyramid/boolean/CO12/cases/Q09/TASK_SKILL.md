# File Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on directory and filename patterns, prioritizing payments directories, tests paths, and generated/v2/models + .py files for @example/core.

## Possible Strategies
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → @example/payments
2. If not, check if path starts with `sdk/tests/` (condition b) → @example/quality
3. If not, check if path contains `generated`, `v2`, or `models` directories **and** filename ends with .py (conditions c/d/e + f) → @example/core
4. Default to @example/sdk-tooling

## Retrieved Lessons
- Implements priority-based path analysis with payments > tests > generated/v2/models/.py hierarchy
- Maintains original order for non-conflicting cases
- Does not assume file content or business logic

## Execution Checklist
- Check if path matches payments directory rule (a): Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
- If not, check if path starts with `sdk/tests/` (b): Is the path within the tests directory?
- If not, check for generated/v2/models directories or .py filename (c/d/e + f): Does the path contain `generated`, `v2`, or `models` and end with .py?
- Default to @example/sdk-tooling if no conditions match

## Cautions
- Conditions must be evaluated in exact priority order
- Default to @example/core if no conditions match
- Maintain original order for non-conflicting cases

Current observations and environment feedback always override this skill.