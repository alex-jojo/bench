# Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for SDK files based on hierarchical path evaluation rules, prioritizing payments directories, then generated/v2/models in test paths, then Python files with those directories.

## Possible Strategies
Evaluate path components against ordered conditions:
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` (condition b)
3. If not, check if `.py` file contains `generated`, `v2`, or `models` (condition c)

## Retrieved Lessons
- **CO-co05-h04**: Payments directories (`sdk/src/payments/` or `sdk/tests/payments/`) override all other conditions and assign to `@example/payments`
- **CO-co05-h18**: For paths with `generated`/`v2` in test paths but no payments directory, assign to `@example/sdk-tooling`
- **co-co05-h09**: Test paths with both `generated` and `v2` directories trigger hierarchical evaluation but are overridden by payments directories

## Execution Checklist
1. **Check for payments directory**: If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` immediately
2. **Check for test paths with tooling directories**: If path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` at any depth, assign `@example/sdk-tooling`
3. **Check for Python files with tooling directories**: If file ends with `.py` and contains `generated`, `v2`, or `models` at any depth, assign `@example/sdk-tooling`
4. **Default**: If none match, assign `@example/core`

## Cautions
- Later directories named `payments` after initial directory are ignored per rule a
- Always prioritize condition a (payments directory) before evaluating generated/v2/models
- The presence of `.py` extension only matters when no higher conditions are met

Current observations and environment feedback always override this skill.