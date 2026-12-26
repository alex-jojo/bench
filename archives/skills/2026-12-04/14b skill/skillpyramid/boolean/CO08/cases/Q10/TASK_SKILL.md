# Codeowners Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which team owns a file based on its path in the repository using hierarchical conditions.

## Possible Strategies
Evaluate path components in order: 
1. Check for immediate `payments` directory after `sdk/src/` or `sdk/tests/` (highest priority)
2. If not, check if path starts with `sdk/tests/`
3. For `sdk/tests/` paths, check for `generated`, `models`, or `v2` directories and file type
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **payments-module-generated-models-to-quality**: Assigns generated/models/v2 files (excluding .py) to @example/quality
- **hierarchical-path-team-assignment**: Uses precedence rules (payments > tests > generated/models)
- **CO-co08-h11**: Paths with `sdk/tests/` + `generated`/`models`/`.py` map to @example/payments (but this may conflict with other rules)
- **CO-co08-h16**: Paths with `models` in `sdk/tests/` map to @example/sdk-tooling if they end with `.py`

## Execution Checklist
1. Split path on `/` and identify filename
2. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
   - If true, assign to `@example/payments`
3. If not, check if path starts with `sdk/tests/` (condition b)
   - If true, evaluate nested conditions:
     - Check for `generated`, `models`, or `v2` directories at any depth (conditions c, e, d)
     - Check if filename ends with `.py` (condition f)
     - If `.py` and contains `generated`/`models`/`v2`, assign to `@example/sdk-tooling`
     - If contains `generated`/`models`/`v2` but not `.py`, assign to `@example/quality`
4. If none of the above, default to `@example/core`

## Cautions
- Ensure conditions are evaluated in strict order (a > b > generated/models)
- Avoid assuming team assignments not explicitly defined by rules
- Verify that `generated`, `models`, and `v2` directories are evaluated at any depth
- Conflicting rules (e.g., CO-co08-h11 vs. hierarchical-path-team-assignment) may require further clarification

Current observations and environment feedback always override this skill.