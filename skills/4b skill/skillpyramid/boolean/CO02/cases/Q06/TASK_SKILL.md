# determine-code-owner-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy conditions.

## Possible Strategies
1. Check if the path satisfies condition a (payments directory after sdk/src/ or sdk/tests/).
2. If not, check if the path starts with sdk/tests/ (condition b).
3. If neither, check for any directory component that is generated (c), v2 (d), or models (e).
4. Use the first matching condition to assign the team, defaulting to @example/core if none apply.

## Retrieved Lessons
- **CO-co02-h16**: Handles generated, v2, or models components by mapping them to specific teams.
- **CO-co02-h03**: Delegates to payments-core-logic for paths under sdk/src/ or sdk/tests/.
- **CO-co02-h07**: Uses payments-core-logic for paths under sdk/src/payments/ or sdk/tests/payments/.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - If yes, team is `@example/payments`.
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes, team is `@example/quality`.
3. **Check condition c, d, or e**:
   - If any directory component is `generated`, team is `@example/sdk-tooling`.
   - If any directory component is `v2`, team is `@example/core`.
   - If any directory component is `models`, team is `@example/core`.
4. **Default**: If none of the above, team is `@example/core`.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c/d/e).
- Verify that generated directory checks are not conflated with other conditions.
- Confirm fallback team selection when no conditions are met.
- Use the first true condition in the sequence to avoid conflicts.