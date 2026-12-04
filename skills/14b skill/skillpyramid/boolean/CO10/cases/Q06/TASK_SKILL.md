# File Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path in the `sdk` directory based on hierarchical conditions involving directory structure and priority rules.

## Possible Strategies
1. **Check for condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments` (highest priority).
2. **Check for generated/v2/models and .py**: If the path contains `generated`, `v2`, or `models` directories (at any depth) **and** the file ends with `.py`, assign to `@example/sdk-tooling`.
3. **Check for `sdk/tests/`**: If the path starts with `sdk/tests/` but does not meet condition a, assign to `@example/quality` unless overridden by generated/v2/models with `.py`.
4. **Default**: If none of the above conditions apply, assign to `@example/core`.

## Retrieved Lessons
- The `path-to-team-assignment-rules` skill provides a structured workflow for evaluating path components against ownership rules, emphasizing strict evaluation order and precedence of conditions.

## Execution Checklist
1. **Check condition a**: Verify if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. If true, assign `@example/payments` immediately.
2. **Check for `generated`, `v2`, or `models`**: If the path contains any of these directories (at any depth) **and** the file ends with `.py`, assign `@example/sdk-tooling`.
3. **Check for `sdk/tests/`**: If the path starts with `sdk/tests/` but does not meet condition a, assign `@example/quality` unless overridden by step 2.
4. **Default assignment**: If none of the above conditions are met, assign `@example/core`.

## Cautions
- Strictly follow evaluation order: condition a must be checked first, as it overrides all other conditions.
- Ensure correct handling of nested directory structures (e.g., `generated/models/file.py` satisfies both `generated` and `models`).
- Do not assume that `.py` files under `sdk/tests/` automatically belong to `@example/quality`; check for generated/v2/models markers first.

Current observations and environment feedback always override this skill.