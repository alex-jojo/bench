# File Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path by evaluating it against specific directory structure and filename conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/...` (condition a). If true, assign `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b). If true, apply deeper directory analysis.
3. If not, check for a `generated` directory (condition c). If true, assign `@example/sdk-tooling`.
4. If not, check for a `v2` directory (condition d). If true, assign `@example/core`.
5. If not, check for a `models` directory (condition e). If true, assign `@example/core`.
6. If not, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
7. If none apply, default to `@example/core`.

## Retrieved Lessons
- **Condition a**: Paths like `sdk/src/payments/...` directly map to `@example/payments` without needing deeper checks.
- **Condition c**: `generated` directories (e.g., `sdk/src/payments/v2/generated/...`) route to `@example/sdk-tooling`.
- **Condition d/e**: `v2` or `models` directories in any depth trigger `@example/core`.
- **Condition f**: `.py` files default to `@example/core` if no other conditions apply.

## Execution Checklist
- **Check path structure**: Does the path start with `sdk/src/payments/...`? If yes, assign `@example/payments`.
- **Check for `generated`**: If present in any directory, assign `@example/sdk-tooling`.
- **Check for `v2` or `models`**: If present in any directory, assign `@example/core`.
- **Check filename**: If ends with `.py`, assign `@example/core`.
- **Default**: If none of the above, assign `@example/core`.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- `generated` directories override lower-priority conditions (e.g., `v2` or `models`).
- `sdk/src/payments/...` paths always take precedence over `sdk/tests/` paths.
- Ensure nested directories (e.g., `v2/generated`) are checked for `generated` or `v2` conditions.
- The default `@example/core` applies only when no conditions are met.

Current observations and environment feedback always override this skill.