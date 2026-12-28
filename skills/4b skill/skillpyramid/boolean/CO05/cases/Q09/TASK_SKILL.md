# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to files based on directory structure and filename rules, following prioritized condition checks.

## Possible Strategies
1. Check if the path meets condition a (payments directory after sdk/src or sdk/tests)
2. If not, check condition b (path starts with sdk/tests)
3. If not, check condition c (contains directory "generated")
4. If not, check condition d (contains directory "v2")
5. If not, check condition e (contains directory "models")
6. If none apply, use default (@example/core)

## Retrieved Lessons
- Condition a takes priority over condition b (payments directory overrides test directory)
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met

## Execution Checklist
- Check if path contains "payments" immediately after sdk/src or sdk/tests
- If yes → team: @example/payments
- Else check if path starts with "sdk/tests/"
- If yes → team: @example/quality
- Else check if path contains "generated" directory
- If yes → team: @example/sdk-tooling
- Else check if path contains "v2" directory
- If yes → team: @example/core
- Else check if path contains "models" directory
- If yes → team: @example/core
- Else → team: @example/core

## Cautions
- Conditions must be evaluated in strict priority order (a > b > c > d > e > default)
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Current observations and environment feedback always override this skill