# Codeowners Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for files in `sdk/src` or `sdk/tests` using prioritized path evaluation rules.

## Possible Strategies
Evaluate path components in strict priority order:
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/`
2. Check if path starts with `sdk/tests/` and contains `generated`, `v2`, or `models` at any depth
3. Check if file ends with `.py` and contains `generated`, `v2`, or `models` at any depth
4. Default to `@example/core` if none of the above conditions match

## Retrieved Lessons
- CO-co05-h18: Prioritize payments directories over generated/v2/models in test paths
- CO-co05-h08: Use hierarchical evaluation for test paths with v2 directories
- CO-co05-h09: Assign @example/sdk-tooling to test paths containing v2 directories

## Execution Checklist
1. **Check for payments directory**: If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`
2. **Check for test path with v2**: If path starts with `sdk/tests/` and contains `v2` at any depth, assign `@example/sdk-tooling`
3. **Check for .py with generated/v2/models**: If file ends with `.py` and contains `generated`, `v2`, or `models` at any depth, assign `@example/quality`
4. **Default assignment**: If none of the above conditions match, assign `@example/core`

## Cautions
- Always evaluate conditions in strict priority order (payments > test paths with v2 > .py files with generated/v2/models > default)
- File extension (.py) only affects condition 3
- The presence of `payments` directory overrides all other conditions
- Avoid assuming test file attributes override payments directory rules

Current observations and environment feedback always override this skill.