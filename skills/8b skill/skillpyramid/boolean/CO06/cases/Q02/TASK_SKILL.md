# File Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on directory structure and filename patterns using priority rules.

## Possible Strategies
1. Check if the path matches condition **a** (payments directory directly after `sdk/src/` or `sdk/tests/`). If yes, assign to `@example/payments`.
2. Else, check if the path starts with `sdk/tests/` (condition **b**). If yes, assign to `@example/quality`.
3. Else, check if any directory component is `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**). If yes, assign to `@example/sdk-tooling`.
4. Else, if the filename ends with `.py` (condition **f**), assign to `@example/core`.

## Retrieved Lessons
- Priority-based path evaluation: Payments directories take precedence over tests directories, which take precedence over generated/v2/models directories.
- Filename suffix rule only applies when no other conditions match.

## Execution Checklist
- Check if path starts with `sdk/tests/` (condition **b**). If true, select `@example/quality`.
- If condition **b** is false, check for `generated`, `v2`, or `models` directories (conditions **c**, **d**, or **e**). If found, select `@example/sdk-tooling`.
- If no directory conditions match, check if filename ends with `.py` (condition **f**). If true, select `@example/core`.
- If all conditions fail, default to `@example/core`.

## Cautions
- Conditions must be evaluated in strict order. Do not skip or reorder checks.
- The filename suffix rule only applies when no other conditions match. Do not apply it prematurely.
- Ensure the path is split correctly into directory components for condition checks.

Current observations and environment feedback always override this skill.