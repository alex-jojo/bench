# File-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team label for a file path based on CODEOWNERS policy rules.

## Possible Strategies
Evaluate path components against ordered conditions: prioritize the "payments" directory immediately after `sdk/src/` or `sdk/tests/`, then check for `generated`, `v2`, or `models` directories at any depth, and default to `@example/core` if none apply.

## Retrieved Lessons
- **CO-co06-h16**: Confirms that paths starting with `sdk/src/payments/` or `sdk/tests/payments/` map directly to `@example/payments`, ignoring deeper subdirectories or file extensions.
- **CO-co06-h01**: Reinforces that `v2` or `generated` directories do not override the `payments` directory rule when condition a is met.
- **CO-co06-h19**: Highlights that `generated` directories in test paths (`sdk/tests/`) map to `@example/core`, but this does not apply here as the path is under `sdk/src/`.

## Execution Checklist
1. Split the file path into components.
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a).
   - If true, assign `@example/payments` and stop further checks.
3. If condition a is false, check if the path starts with `sdk/tests/` (condition b).
   - If true, assign `@example/quality` (based on CO-co06-h04).
4. If neither a nor b applies, check for `generated`, `v2`, or `models` directories at any depth (conditions c, d, e).
   - If any are present, assign `@example/sdk-tooling` (based on CO-co06-h02).
5. If none of the above conditions are met, default to `@example/core`.

## Cautions
- Strictly follow the evaluation order: condition a > b > c/d/e.
- Avoid assuming team mappings not explicitly defined in the rules.
- Ensure generated/v2/models checks consider any depth in the path.

Current observations and environment feedback always override this skill.