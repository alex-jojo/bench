# Codeowner Determination by Path Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the team owning a file based on its path components using predefined rules.

## Possible Strategies
Evaluate the file path against the following conditions in order of priority:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. Check if the path starts with `sdk/tests/` (condition b).
3. Check for any directory component exactly `generated` (condition c).
4. Check for any directory component exactly `v2` (condition d).
5. Check for any directory component exactly `models` (condition e).
6. Check if the filename ends with `.py` (condition f).

## Retrieved Lessons
- **downward-atomic-extraction-shared-part**: Analyze directory components in order of priority.
- **CO-co12-h02**: Use shared logic to evaluate directory components for team assignment.

## Execution Checklist
1. **Check condition a**: The directory immediately after `sdk/src/` or `sdk/tests/` is `payments`?  
   - Path: `sdk/src/orders/v2/custom/models/dispatch.ts` → No (directory is `orders`).
2. **Check condition b**: Path starts with `sdk/tests/`?  
   - Path: `sdk/src/...` → No.
3. **Check condition c**: Any directory component is `generated`?  
   - Path: `sdk/src/orders/v2/custom/models/...` → No.
4. **Check condition d**: Any directory component is `v2`?  
   - Path: `sdk/src/orders/v2/...` → Yes (directory `v2` is present).
   - **Team assigned**: `@example/sdk-tooling` (based on condition d).

## Cautions
- Conditions are evaluated in strict order. Ensure the path is analyzed correctly.
- If no conditions are met, default to `@example/core`.
- The presence of `v2` in the path directly influences the team assignment.