# determine-team-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path based on directory structure and naming conventions according to the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (condition a) - if true, assign to @example/payments.
2. Check if the path starts with `sdk/tests/` (condition b) - if true, assign to @example/sdk-tooling.
3. Check if any directory component is exactly `generated` (condition c) - if true, assign to @example/sdk-tooling.
4. Check if any directory component is exactly `v2` (condition d) - if true, assign to @example/core.
5. Check if any directory component is exactly `models` (condition e) - if true, assign to @example/core.
6. If none of the above, assign to @example/core (default).

## Retrieved Lessons
- **CO-co03-h04**: Files in `sdk/src/payments/` are assigned to @example/payments.
- **CO-co03-h19-revised**: Files with `generated` directory are assigned to @example/sdk-tooling.
- **CO-co03-h20**: Files in `sdk/src/payments/` are validated and assigned to @example/payments.

## Execution Checklist
- **Check condition a**: Is the directory after `sdk/src/` exactly `payments`?  
  - Path: `sdk/src/orders/v1/generated/models/dispatch.py` → No (directory is `orders`).
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - Path: `sdk/src/orders/...` → No.
- **Check condition c**: Does the path contain a `generated` directory component?  
  - Path: `sdk/src/orders/v1/generated/models/` → Yes.
  - Assign to **@example/sdk-tooling** (condition c is true).

## Cautions
- Conditions are evaluated in order of priority: a > b > c > d > e.
- If `generated` is present, it overrides other conditions (e.g., `models`).
- Always verify the path against all conditions before assigning a team.
- The default team is **@example/core** if none of the conditions apply.