# Determine Team from File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Analyze the file path against the defined conditions to identify the team.
2. Check for directory structures and filename patterns that match the specified rules.
3. Evaluate conditions in order of priority: a (payments directory), b (sdk/tests prefix), c (generated), d (v2), e (models).

## Retrieved Lessons
- Lessons from CO-co02-h06, CO-co02-h08, and payments-core-logic about test file ownership and directory structure analysis.
- Use of payments-core-logic for handling payments module operations under sdk/src/ or sdk/tests/ directories with versioning and generated/models components.

## Execution Checklist
- Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, assign `@example/payments`.
- If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, delegate to `payments-core-logic`.
- If condition b is false, check for `generated` (condition c), `v2` (condition d), or `models` (condition e) in the path.
- Use the first true condition to determine the team:
  - `generated` → `@example/sdk-tooling`
  - `v2` → `@example/core`
  - `models` → `@example/core`
- Default to `@example/core` if no conditions are met.

## Cautions
- Ensure conditions are evaluated in order of priority.
- Verify that the path components match the exact rules without relying on partial matches.
- Current observations and environment feedback always override this skill.