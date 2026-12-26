# Hierarchical Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine code ownership for files in an SDK repository based on directory structure and precedence rules.

## Possible Strategies
1. Check for `sdk/src/payments/` or `sdk/tests/payments/` (highest priority)
2. If not, check for `sdk/tests/` with nested conditions
3. For `sdk/tests/` paths, evaluate presence of `generated`, `models`, or `v2` directories
4. Default to `@example/core` for unclassified cases

## Retrieved Lessons
- **payments-module-generated-models-to-quality**: Files with `generated`/`models` directories may map to quality, but only when condition a is not satisfied
- **CO-co08-h10**: Paths starting with `sdk/tests/payments/` explicitly map to `@example/payments` regardless of nested directories
- **CO-co08-h13**: Confirms condition a takes precedence over `generated`/`models` directories in test paths

## Execution Checklist
1. **Check for condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes → Assign to `@example/payments` (highest priority)
2. **If not, check for condition b**: Does the path start with `sdk/tests/`?
   - If yes → Evaluate nested conditions:
     - If path contains `generated`, `models`, or `v2` at any depth and file is not `.py` → Assign to `@example/quality`
     - If file ends with `.py` → Assign to `@example/sdk-tooling`
3. **If not, check for condition c/d/e**: Does the path contain `generated`, `models`, or `v2` at any depth?
   - If yes and file is `.py` → Assign to `@example/sdk-tooling`
   - If yes and not `.py` → Assign to `@example/core` or `@example/quality` (context-dependent)
4. **Default**: Assign to `@example/core`

## Cautions
- Condition a (payments directory) always overrides other conditions
- `generated`/`models` directories in test paths only affect assignment when condition a is false
- `.py` files in test paths with `generated`/`models` map to `@example/sdk-tooling`
- Avoid assuming `@example/quality` for test files unless explicitly triggered by non-`.py` files with `generated`/`models`

Current observations and environment feedback always override this skill.