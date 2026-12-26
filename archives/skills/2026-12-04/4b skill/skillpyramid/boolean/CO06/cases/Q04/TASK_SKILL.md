# determine-team-by-file-path: Team Assignment for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on directory structure and filename rules, following the prioritized conditions (a → b → c → d → e → f).

## Possible Strategies
1. Split the file path into components and check each condition in order.
2. If a condition is met, assign the corresponding team.
3. If none of the conditions are met, use the default team (`@example/core`).

## Retrieved Lessons
- **CO-co06-h12**: Applies directory and filename rules to determine team ownership.
- **CO-co06-h04**: Handles test files starting with `sdk/tests/` by defaulting to `@example/quality`.
- **CO-co06-h11**: Assigns `@example/quality` to `sdk/tests/` paths unless overridden by `payments` or other conditions.

## Execution Checklist
- Split the file path into components.
- Check if the directory after `sdk/src/` is `payments` (condition a). If true, assign `@example/payments`.
- Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
- Check if any directory component is `generated` (condition c). If true, assign `@example/sdk-tooling`.
- Check if any directory component is `v2` (condition d). If true, assign `@example/core`.
- Check if any directory component is `models` (condition e). If true, assign `@example/core`.
- Check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
- If none of the conditions are met, assign the default team: `@example/core`.

## Cautions
- Ensure the path is correctly split into components.
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- The default team (`@example/core`) is only used when none of the conditions apply.
- The filename suffix (`.py`) only overrides if no other conditions are met.
- The `payments` directory under `sdk/src/` always maps to `@example/payments`, overriding other conditions.