# path-team-determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path in a repository by analyzing its structure against predefined conditions.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. If true, return `@example/payments`.
2. Check if any directory component is exactly `generated`. If true, return `@example/core`.
3. Check if any directory component is exactly `v2`. If true, return `@example/core`.
4. Check if any directory component is exactly `models`. If true, return `@example/core`.
5. If none of the above conditions are met, return the default team `@example/core`.

## Retrieved Lessons
- **path-team-determination**: Evaluates conditions in order (a → c → d → e → default).
- **CO-co07-h15**: Uses path-team-determination for `sdk/tests/payments/` paths.
- **CO-co07-h14**: Uses first true condition in evaluation order.

## Execution Checklist
- Split the path into components.
- Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. If true, return `@example/payments`.
- If not, check if any directory component is exactly `generated`. If true, return `@example/core`.
- If not, check if any directory component is exactly `v2`. If true, return `@example/core`.
- If not, check if any directory component is exactly `models`. If true, return `@example/core`.
- If none of the above, return `@example/core`.

## Cautions
- Conditions must be evaluated in the specified order (a → c → d → e → default).
- The default team is only used when none of the conditions are met.
- File extensions (e.g., `.py`, `.test.ts`) do not influence team determination.
- Current observations and environment feedback always override this skill.