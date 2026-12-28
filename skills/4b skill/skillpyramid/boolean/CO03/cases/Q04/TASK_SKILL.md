# determine-team-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path based on directory structure and conditions.

## Possible Strategies
1. Analyze the file path components against the conditions a, b, c, d, e in order.
2. Check if the path starts with `sdk/src/payments/` (condition a) or `sdk/tests/` (condition b).
3. Check for directories `generated` (c), `v2` (d), or `models` (e) at any depth.
4. Use the first true condition to determine the team; if none are true, use the default.

## Retrieved Lessons
- **CO-co03-h18**: Processes files in `sdk/src/orders/...`, delegating payment logic to `payments-module-logic` when applicable.
- **CO-co03-h04**: Assigns files in `sdk/src/payments/...` to `@example/payments`.

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - Path: `sdk/src/orders/...` → No (directory is `orders`).
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - Path: `sdk/src/...` → No.
- **Check condition c**: Is there a directory component exactly `generated`?  
  - Path: `sdk/src/orders/v2/custom/models/...` → No.
- **Check condition d**: Is there a directory component exactly `v2`?  
  - Path: `sdk/src/orders/v2/...` → Yes (v2 is a directory component).
  - **Team**: `@example/core` (as per CO-co03-h18 for `orders` directory with `v2`).
- **Check condition e**: Is there a directory component exactly `models`?  
  - Path: `sdk/src/orders/v2/custom/models/...` → Yes, but condition d already applies.

## Cautions
- Ensure path analysis follows the exact conditions and default rules.
- If `v2` is present, prioritize it over `models` as per condition order.
- The default team is `@example/core` when none of the conditions are met.