# Code Owner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the file owner team based on the file path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b).
2. If not, check if the path contains a `models` directory (condition e).
3. If not, check if the path contains a `v2` directory (condition d).
4. If none of the above, use the default team.

## Retrieved Lessons
- If the path starts with `sdk/tests/`, the team is `@example/quality`.
- If the path contains a `models` directory, the team is `@example/core`.
- If the path contains a `v2` directory, the team is `@example/quality`.

## Execution Checklist
- Check if the path starts with `sdk/tests/`: `sdk/tests/orders/v2/custom/models/dispatch.test.ts` → true.
- Check if the path contains a `models` directory: yes → override condition b.
- Use the team associated with `models` → `@example/core`.

## Cautions
- Conditions are evaluated in order, so earlier conditions override later ones.
- Ensure the path is correctly parsed and no conflicting conditions are present.
Current observations and environment feedback always override this skill.