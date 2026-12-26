# SDK Team Assignment Pattern

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and path interpretation rules.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (b) → assign to `@example/quality`.
2. Check if the directory after `sdk/src/` is `payments` (a) → assign to `@example/payments`.
3. Check if any directory component is `generated` (c), `v2` (d), or `models` (e) → assign to `@example/sdk-tooling`.
4. Default to `@example/core` if none of the above conditions are met.

## Retrieved Lessons
- **sdk-team-assignment-pattern**: Prioritizes conditions in the order `a → b → c/d/e → default`.
- **payments-team-determination**: Focuses on `payments` directory after `sdk/src/` or `sdk/tests/`.
- **CO-co05-h04**: Validates that `v2` or other components trigger `sdk-tooling`.

## Execution Checklist
- **Check condition a**: Is the directory after `sdk/src/` exactly `payments`?  
  → Path: `sdk/src/orders/...` → No (directory is `orders`).
- **Check condition b**: Does the path start with `sdk/tests/`?  
  → Path: `sdk/src/...` → No.
- **Check condition d**: Is there a directory component `v2`?  
  → Path: `sdk/src/orders/v2/...` → Yes (directory `v2`).
- **Assign team**: Based on condition d → `@example/sdk-tooling`.

## Cautions
- Conditions are evaluated in strict order: `a → b → c/d/e → default`.
- Ensure the path is parsed correctly and no conflicting components override earlier conditions.
- Use the default only if all conditions (a, b, c, d, e) are false.
- The filename ending with `.py` (f) is not a direct condition but may influence if multiple conditions are met.

Current observations and environment feedback always override this skill.