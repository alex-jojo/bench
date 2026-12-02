# codeowner-determination-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using repository-specific rules and conditions.

## Possible Strategies
Evaluate the file path against the defined conditions in order. If a condition is met, assign the corresponding team. Otherwise, use the default.

## Retrieved Lessons
- CO-co02-h06: Test files under `sdk/tests/` use payments logic.
- CO-co02-h08: Tests directory determines team via payments logic.
- CO-co02-h10: Tests directory delegates to payments-core-logic for team determination.

## Execution Checklist
1. **Check condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.  
   - Path: `sdk/tests/orders/v1/custom/models/dispatch.test.ts` → Directory after `sdk/tests/` is `orders` → **False**.

2. **Check condition b**: The path starts with `sdk/tests/`.  
   - Path starts with `sdk/tests/` → **True**.  
   - Use payments-core-logic to determine team.

3. **Check condition c**: A directory component is exactly `generated`.  
   - Path contains `orders`, `v1`, `custom`, `models` → **False**.

4. **Check condition d**: A directory component is exactly `v2`.  
   - Path contains `v1` → **False**.

5. **Check condition e**: A directory component is exactly `models`.  
   - Path contains `models` → **True**.  
   - Payments-core-logic evaluates this and determines the team.

6. **Default**: If none of the conditions are met, use the default team (`@example/core`).

## Cautions
- Ensure path components are evaluated in order.
- Verify that conditions are checked against the exact directory structure and filename suffix.
- If the path contains `models`, it may trigger the payments team due to the `models` directory component.
- The team is determined by the first matching condition or the default.

Current observations and environment feedback always override this skill.