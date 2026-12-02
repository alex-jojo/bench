# Determine File Owner by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on directory and filename conditions.

## Possible Strategies
Evaluate the file path against a series of conditions in order. The first matching condition determines the team. If none match, use the default team.

## Retrieved Lessons
- Lessons from CO-co03-h04, CO-co03-h19, and CO-co03-h02 about directory and filename-based team assignment.

## Execution Checklist
1. **Check condition a**: The directory immediately after `sdk/src/` is `payments`. If true, assign to `@example/payments`.
2. **Check condition d**: A directory component is exactly `v2`. If true, assign to `@example/quality`.
3. **Check condition e**: A directory component is exactly `models`. If true, assign to `@example/sdk-tooling`.
4. **Check condition b**: The path starts with `sdk/tests/`. If true, assign to `@example/quality`.
5. **Check condition c**: A directory component is exactly `generated`. If true, assign to `@example/sdk-tooling`.
6. **Check condition f**: The filename ends with `.py`. If true, assign to `@example/core`.
7. **Default**: If none of the above conditions are met, assign to `@example/core`.

## Cautions
- Ensure conditions are evaluated in order. Avoid assuming conditions not explicitly stated in the problem.
- The presence of multiple conditions (e.g., `v2` and `models`) may require prioritization based on the order of evaluation.
- The default team (`@example/core`) is used only when none of the specific conditions are met.