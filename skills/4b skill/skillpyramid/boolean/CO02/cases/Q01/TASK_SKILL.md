# Codeowners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the conditions in order: 
1. If the path starts with `sdk/tests/`, label is `@example/quality`.
2. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, label is `@example/payments`.
3. If any directory is `generated`, `v2`, or `models`, label is `@example/sdk-tooling`.
4. Default: `@example/core`.

## Retrieved Lessons
- **CO-co02-h18**: The path `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` is labeled `@example/quality` because it starts with `sdk/tests/`, overriding other conditions.
- **CO-co02-h14**: Paths in `sdk/tests/` are prioritized over `sdk/src/payments/` for team assignment.
- **CO-co02-h20**: If the path starts with `sdk/tests/payments/`, the team is `@example/payments`, overriding other conditions.

## Execution Checklist
1. Check if the path starts with `sdk/tests/` (condition b). If true, label is `@example/quality`.
2. If not, check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, label is `@example/payments`.
3. If not, check if any directory is `generated`, `v2`, or `models` (conditions c/d/e). If true, label is `@example/sdk-tooling`.
4. If none apply, use the default `@example/core`.

## Cautions
- Conditions are evaluated in strict order: `b` (path starts with `sdk/tests/`) takes precedence over `a` (payments directory), which takes precedence over `c/d/e` (generated, v2, models).
- Always prioritize `b` when the path starts with `sdk/tests/`.
- The presence of multiple conditions (e.g., `payments` and `generated`) does not override the first true condition in the ordered sequence.