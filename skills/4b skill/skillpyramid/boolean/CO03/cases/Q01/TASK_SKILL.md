# determine-file-team-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path in the SDK based on directory and filename rules.

## Possible Strategies
1. Check if the path meets condition a (payments directory) first.
2. If not, check condition b (path starts with sdk/tests/).
3. If neither a nor b is met, check for conditions c (generated), d (v2), e (models), or f (.py) in order.
4. Apply the first true condition; otherwise, use the default.

## Retrieved Lessons
- **CO-co03-h18**: Processes files in sdk/src/orders/ directory, delegating payment logic to payments-module-logic when applicable.
- **CO-co03-h04**: Determines team ownership for files in sdk/src/payments/ directory by reusing shared payment module logic.
- **CO-co03-h08**: Determines team assignment for files in sdk/src/payments/ directory by reusing shared payment module logic.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - Path: `sdk/src/orders/v2/generated/models/dispatch.py` → No (directory is `orders`).
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Path: `sdk/src/...` → No.
3. **Check condition c**: Is there a directory component exactly `generated`?  
   - Path: `sdk/src/orders/v2/generated/...` → Yes.
   - **Team**: `@example/sdk-tooling` (generated directory).

## Cautions
- Conditions are checked in order of priority: a > b > c > d > e > f.
- Ensure conditions are evaluated strictly in sequence. Avoid assumptions about directory depth unless explicitly stated.
- If multiple conditions are met, the first true condition determines the team.
- The default team is `@example/core` if none of the conditions are met.