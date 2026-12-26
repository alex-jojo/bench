# Payments Team Identifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for files in the `sdk/src/payments/` directory structure using the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (condition a). If true, assign `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
3. If not, check for `generated` (c), `v2` (d), or `models` (e) directories at any depth. If any are present, assign `@example/sdk-tooling`.
4. If none of the above, assign the default `@example/core`.

## Retrieved Lessons
- **payments-module-identifier**: Prioritizes `payments` directory after `sdk/src/` or `sdk/tests/` (condition a).
- **CO-co11-h15**: Validates that `payments` must be the immediate child of `sdk/src/` or `sdk/tests/`.
- **CO-co11-h17**: Checks for `v2` directory if `payments` is not present.
- **CO-co11-h06**: Handles `.py` files in `models` directories as a secondary condition.

## Execution Checklist
- [ ] Confirm path starts with `sdk/src/payments/` (condition a)
- [ ] If not, check if path starts with `sdk/tests/` (condition b)
- [ ] If not, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
- [ ] If not, assign default `@example/core`

## Cautions
- Always prioritize condition a over deeper directories (e.g., `v2`, `models`).
- The `payments` directory must be the immediate child of `sdk/src/` or `sdk/tests/` to trigger condition a.
- Environment feedback always overrides this skill's recommendations.