# SDK Team Assignment Pattern

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file in the sdk directory based on its path structure and directory components.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` is `payments` (condition a). If true, assign to `@example/payments`.
2. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
3. If conditions 1 and 2 are false, check if any directory component is `generated` (c), `v2` (d), or `models` (e). If true, assign to `@example/sdk-tooling`.
4. If none of the above conditions are met, assign to `@example/core`.

## Retrieved Lessons
- **payments-team-determination**: Assigns `@example/payments` when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.
- **sdk-team-assignment-pattern**: Prioritizes conditions a → b → c/d/e → default.
- **CO-co05-h04**: Validates that multiple conditions (e.g., `generated` and `models`) do not override the first applicable condition.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - For `sdk/src/orders/v1/generated/models/dispatch.py`: No (directory after `sdk/src/` is `orders`).
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - For `sdk/src/orders/v1/generated/models/dispatch.py`: No.
- **Check condition c/d/e**: Does the path contain `generated`, `v2`, or `models` in any directory?  
  - For `sdk/src/orders/v1/generated/models/dispatch.py`: Yes (`generated` and `models` are present).
- **Assign team**: Based on the first true condition (c), assign to `@example/sdk-tooling`.

## Cautions
- Conditions are evaluated in strict order: a → b → c/d/e → default. Do not skip or reverse conditions.
- If multiple conditions (e.g., `generated` and `models`) are true, the first applicable one determines the team.
- The default team (`@example/core`) is only used when none of the specific conditions are met.
- Always verify directory components at all depths, not just immediate parents.