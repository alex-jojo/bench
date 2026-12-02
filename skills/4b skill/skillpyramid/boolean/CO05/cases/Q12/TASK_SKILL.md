# SDK Team Assignment Pattern

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team assignment for a file based on its path structure using prioritized directory and filename analysis.

## Possible Strategies
1. Split the file path into components starting from `sdk/src/` or `sdk/tests/`.
2. Check conditions in order: 
   - **a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`.
   - **b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
   - **c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`.
   - **Default**: Assign to `@example/core` if none of the above conditions apply.

## Retrieved Lessons
- **sdk-team-assignment-pattern**: Prioritizes checking conditions in strict order (a → b → c/d/e → default).
- **payments-team-determination**: Focuses on `payments` directory immediately after `sdk/src/` or `sdk/tests/`.
- **CO-co05-h04**: Validates that multiple conditions (e.g., `generated` and `v2`) do not override the first applicable condition.

## Execution Checklist
- Split the path into components: `sdk/src/orders/v2/generated/models/dispatch.py`.
- Check if the directory after `sdk/src/` is `payments` → **No** (it is `orders`).
- Check if the path starts with `sdk/tests/` → **No** (it starts with `sdk/src/`).
- Check for any directory component matching `generated`, `v2`, or `models` → **Yes** (`generated` and `models` are present).
- Assign to `@example/sdk-tooling` based on condition c/d/e.

## Cautions
- Conditions must be evaluated in strict order (a → b → c/d/e → default).
- The presence of multiple conditions (e.g., `generated` and `v2`) does not override the first applicable condition.
- The default team (`@example/core`) is only used when none of the specific conditions are met.
- Current observations and environment feedback always override this skill.