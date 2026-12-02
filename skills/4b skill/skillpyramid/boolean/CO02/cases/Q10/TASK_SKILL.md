# Codeowners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path under `sdk/src/` or `sdk/tests/` directories based on directory structure and file type.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (condition a). If true, delegate to `@example/payments`.
2. If condition a is false, check for `generated` (condition c), `v2` (condition d), or `models` (condition e) in the path.
3. Use the first true condition to determine the team:
   - `generated` → `@example/sdk-tooling`
   - `v2` → `@example/core`
   - `models` → `@example/core`
4. Default to `@example/core` if no conditions are met.

## Retrieved Lessons
- **payments-core-logic**: Handles versioning, model handling, and directory-based team determination.
- **CO-co02-h17**: Delegates payments logic for v2/custom/models paths.
- **CO-co02-h07**: Uses payments-core-logic for sdk/src/payments/ paths.

## Execution Checklist
- Check if the path starts with `sdk/src/payments/` (condition a). If true, team is `@example/payments`.
- If condition a is false, check for `generated`, `v2`, or `models` in the path.
- Apply the first true condition's team assignment.
- Default to `@example/core` if no conditions are met.

## Cautions
- Ensure `payments` directory checks (condition a) take precedence over other conditions.
- Avoid misinterpreting `generated/models` directories as other team components.
- Verify that versioning and generated/models components are handled as contextual modifiers.