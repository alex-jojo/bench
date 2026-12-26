# Determine File Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership of a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the ordered conditions (c, b, a) and default. The first true condition determines the team; otherwise, the default is used.

## Retrieved Lessons
- **Condition c** (directory component is generated, v2, or models) takes precedence over condition b (path starts with sdk/tests) and condition a (directory after sdk/src/ or sdk/tests/ is payments).
- **Condition b** (path starts with sdk/tests) maps to the team `@example/quality`.
- **Condition a** (directory after sdk/src/ or sdk/tests/ is payments) maps to the team `@example/payments`.
- The default team is `@example/core`.

## Execution Checklist
1. Check if any directory component is exactly `generated`, `v2`, or `models` (condition c). If true, assign team `@example/sdk-tooling`.
2. If condition c is not met, check if the path starts with `sdk/tests/` (condition b). If true, assign team `@example/quality`.
3. If condition b is not met, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, assign team `@example/payments`.
4. If none of the conditions are met, use the default team `@example/core`.

## Cautions
- Ensure the path is evaluated in the correct order of conditions (c → b → a).
- Prioritize condition c if the path contains `generated`, `v2`, or `models`.
- The default team (`@example/core`) applies only when none of the conditions are met.
- Current observations and environment feedback always override this skill.