# Hierarchical Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the repository team ownership for a file path based on a strict order of hierarchical conditions.

## Possible Strategies
Evaluate the file path according to the following ordered conditions:
1. **Condition a**: Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (immediate `payments` subdirectory under `sdk/src/` or `sdk/tests/`)
2. **Condition c/d/e**: If a fails, check for any directory component containing `generated`, `v2`, or `models` at any depth
3. **Condition b**: If c/d/e fails, check if the path starts with `sdk/tests/`
4. **Condition f**: If b fails, check if the filename ends with `.py`
5. **Default**: If none apply, use the default team assignment

## Retrieved Lessons
- **hierarchical-path-team-assignment-framework**: Provides structure for hierarchical path evaluation
- **path-based-team-assignment-logic**: Defines condition evaluation order
- **CO-co01-h02**: Identifies refund.test.ts as a test file in payments
- **CO-co01-h11**: Prioritizes `v2` and `models` directories for `@example/core` assignment
- **CO-co01-h06**: Assigns `@example/quality` to paths starting with `sdk/tests/`

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If true, assign to `@example/payments`
2. **Check Condition c/d/e**: Does the path contain any directory component with `generated`, `v2`, or `models` at any depth?
   - If true, assign to `@example/core`
3. **Check Condition b**: Does the path start with `sdk/tests/`?
   - If true, assign to `@example/quality`
4. **Check Condition f**: Does the filename end with `.py`?
   - If true, assign to `@example/sdk-tooling`
5. **Default**: If none of the above conditions are met, assign to `@example/core`

## Cautions
- Must strictly follow evaluation order; later conditions must not override earlier matches.
- Must handle any depth directory checks for generated/v2/models.
- Ignore filename content for condition a evaluation.
- If the path contains both `v2` and `models` directories, prioritize `@example/core` assignment.
- If the path starts with `sdk/tests/` but not under `payments`, assign to `@example/quality`.

Current observations and environment feedback always override this skill.