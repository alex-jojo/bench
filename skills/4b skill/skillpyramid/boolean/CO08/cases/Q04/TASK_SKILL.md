# Code Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using a set of prioritized conditions.

## Possible Strategies
Evaluate the file path against conditions a, b, c in order. If none apply, use the default team.

## Retrieved Lessons
- **CO-co08-h08**: If condition c (generated directory) is true, the team is `@example/core`.
- **CO-co08-h11**: If condition b (path starts with `sdk/tests/`) is true, the team is `@example/payments`.
- **CO-co08-h05**: If condition c (generated directory) is true, the team is `@example/sdk-tooling`.

## Execution Checklist
1. Split the path into components and check for the last component (filename).
2. Check condition a: The directory immediately after `sdk/src/` is `payments`. 
   - If true, team is `@example/payments`.
3. If a is false, check condition b: The path starts with `sdk/tests/`.
   - If true, team is `@example/payments`.
4. If b is false, check condition c: Any directory component is exactly `generated`.
   - If true, team is `@example/core`.
5. If c is false, check condition d: Any directory component is exactly `v2`.
   - If true, team is `@example/sdk-tooling`.
6. If d is false, check condition e: Any directory component is exactly `models`.
   - If true, team is `@example/quality`.
7. If none of the above, use the default team: `@example/core`.

## Cautions
- Conditions are evaluated in strict order. Default is not explicitly defined but must be chosen from allowed labels.
- The filename ending in `.py` (condition f) is irrelevant if higher-priority conditions are met.
- In cases where multiple conditions are met, the first true condition in the order (a, b, c, d, e) is used.
- If the path meets both `models` and `v2`, `models` takes precedence based on feedback.