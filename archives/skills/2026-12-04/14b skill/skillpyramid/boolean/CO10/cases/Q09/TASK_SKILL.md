# Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a file path to the correct team based on hierarchical conditions involving directory structure, file type, and priority rules.

## Possible Strategies
Evaluate path components against ordered conditions to determine the owning team, prioritizing the presence of 'payments' immediately after 'sdk/src/' or 'sdk/tests/'.

## Retrieved Lessons
The retrieved skill "path-to-team-assignment-rules" contributes logic for evaluating path components against ownership rules, including:
- Checking for 'payments' immediately after 'sdk/src/' or 'sdk/tests/'.
- Evaluating for generated/v2/models directories combined with .py files.
- Defaulting to quality for 'sdk/tests/' paths not meeting other conditions.

## Execution Checklist
1. **Check condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`.
2. **Check condition 2**: If the path contains any of `generated`, `v2`, or `models` (at any depth) **and** the file ends with `.py`, assign to `@example/sdk-tooling`.
3. **Check condition 3**: If the path starts with `sdk/tests/` and does not meet condition 2, assign to `@example/quality`.
4. **Default**: If none of the above conditions apply, assign to `@example/core`.

## Cautions
- Must strictly follow condition evaluation order; later conditions are only checked if earlier ones are false.
- `@example/payments` takes precedence over all other conditions.
- `generated`, `v2`, or `models` directories combined with `.py` files override `@example/quality` and other lower-priority rules.
- `sdk/tests/` paths default to `@example/quality` unless overridden by `generated`, `v2`, or `models` with `.py`.

Current observations and environment feedback always override this skill.