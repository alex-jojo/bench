# Codeowners Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a changed file based on its path using a prioritized set of conditions.

## Possible Strategies
1. Parse the file path into directory components.
2. Check if the path meets condition a (payments directory).
3. Check if the path meets condition b (tests directory).
4. Check if the path meets condition e (models directory).
5. Use the default team if no conditions match.

## Retrieved Lessons
- **Condition a (payments directory)**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` map to `@example/payments`. This takes precedence over other conditions.
- **Condition b (tests directory)**: Paths starting with `sdk/tests/` map to `@example/quality`, but this is overridden if other conditions (like `payments` or `models`) are met.
- **Condition e (models directory)**: Paths containing `models` at any depth map to `@example/core` if no higher-priority conditions are met.
- **Default team**: If none of the conditions are met, the default team is `@example/sdk-tooling`.

## Execution Checklist
- **Check condition a**: Is the path under `sdk/src/payments/` or `sdk/tests/payments/`?  
  - If yes: Team is `@example/payments`.
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - If yes: Team is `@example/quality` (but override if condition a or e is true).
- **Check condition e**: Does the path contain `models` at any depth?  
  - If yes: Team is `@example/core`.
- **Default**: If none of the above, use `@example/sdk-tooling`.

## Cautions
- Conditions are evaluated in strict order. For example, `models` (condition e) takes precedence over the default team.
- Avoid assuming ownership based on filenames (e.g., `.py` files) unless explicitly stated in conditions.
- Ensure the path is split correctly and all conditions are checked in sequence.

Current observations and environment feedback always override this skill.