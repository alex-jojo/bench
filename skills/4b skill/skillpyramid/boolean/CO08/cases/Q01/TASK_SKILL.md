# Codeowners Path Analyzer

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership based on the file path structure using prioritized directory and filename conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b)
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
3. Check for `v2` directory (condition d)
4. Check for `models` directory (condition e)
5. Check if the filename ends with `.py` (condition f)
6. Default to `@example/core` if no conditions are met

## Retrieved Lessons
- CO-co08-h01: `v2` directory takes precedence over other conditions
- CO-co08-h15: `sdk/tests/` paths are assigned to `@example/quality`
- CO-co08-h09: `payments` directory after `sdk/src/` or `sdk/tests/` assigns to `@example/payments`

## Execution Checklist
1. Split the path into components
2. Check if the path starts with `sdk/tests/`:
   - If yes, assign to `@example/quality`
3. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`:
   - If yes, assign to `@example/payments`
4. Check if any directory component is `v2`:
   - If yes, assign to `@example/core`
5. Check if any directory component is `models`:
   - If yes, assign to `@example/sdk-tooling`
6. Check if the filename ends with `.py`:
   - If yes, assign to `@example/sdk-tooling`
7. If none of the above, assign to `@example/core`

## Cautions
- Always check conditions in order of priority (a > b > c > d > e > f)
- Ensure `payments` directory is immediately after `sdk/src/` or `sdk/tests/`
- `v2` directory takes precedence over other conditions
- `models` directory is only checked if no earlier conditions are met
- Filename checks (f) only apply if no earlier conditions are met