# Codeowner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership of a file based on its path using a prioritized set of conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition **b**). If true, map to `@example/quality`.
2. If condition **b** is false, check for presence of `generated`, `v2`, or `models` directories (conditions **c/d/e**). If true, map to `@example/sdk-tooling`.
3. If neither **b** nor **c/d/e** apply, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition **a**). If true, map to `@example/payments`.
4. If all previous conditions are false, check if the filename ends with `.py` (condition **f**). If true, default to `@example/core`.

## Retrieved Lessons
- Paths starting with `sdk/tests/` are consistently mapped to `@example/quality` (CO-co11-h10, CO-co11-h16).
- Presence of `generated`, `v2`, or `models` directories maps to `@example/sdk-tooling` when condition **b** is false (CO-co11-h18).
- Condition **b** takes precedence over **c/d/e** due to prioritization (CO-co11-h09, CO-co11-h10).

## Execution Checklist
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes, select `@example/quality` and complete.
- **Check condition c/d/e**: If condition **b** is false, does the path contain `generated`, `v2`, or `models`?  
  - If yes, select `@example/sdk-tooling` and complete.
- **Check condition a**: If neither **b** nor **c/d/e** apply, is the directory after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - If yes, select `@example/payments` and complete.
- **Check condition f**: If all previous conditions fail, does the filename end with `.py`?  
  - If yes, select `@example/core` and complete.

## Cautions
- Conflicting conditions (e.g., `sdk/tests/` + `generated` directories) are resolved by prioritizing condition **b**.
- Filename patterns (condition **f**) are only evaluated if all other conditions are false.
- The priority order of conditions is critical for accurate determination.

Current observations and environment feedback always override this skill.