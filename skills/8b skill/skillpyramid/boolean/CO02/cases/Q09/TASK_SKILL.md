# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on a prioritized evaluation of directory and filename patterns.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (Condition a) → Team: @example/payments
2. If not, check if the path starts with `sdk/tests/` but not `sdk/tests/payments/` (Condition b) → Team: @example/quality
3. If not, check for any directory component being `generated`, `v2`, or `models` (Conditions c/d/e) → Team: @example/sdk-tooling
4. If none match, default to @example/core

## Retrieved Lessons
- Prioritized condition evaluation (a > b > c/d/e) from team-ownership-rules
- Directory component analysis for generated/v2/models patterns
- File extensions (e.g., .ts) are irrelevant for team determination

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → If yes, select @example/payments
- Else, check if path starts with `sdk/tests/` (but not payments) → If yes, select @example/quality
- Else, scan all directory components for `generated`, `v2`, or `models` → If found, select @example/sdk-tooling
- Else, default to @example/core

## Cautions
- Conditions must be evaluated in strict priority order: a > b > c/d/e
- The presence of `models` in the path (e.g., `models/dispatch.test.ts`) does not override condition b
- File extensions like `.ts` are ignored for team determination

Current observations and environment feedback always override this skill.