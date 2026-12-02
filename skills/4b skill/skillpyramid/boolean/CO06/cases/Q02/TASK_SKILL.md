# determine-team-by-path-structure: Team Assignment for Test Files

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns team ownership for file paths starting with `sdk/tests/` based on directory structure and filename rules.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
2. If not, check for `v2` directory (condition d) or `models` directory (condition e). If found, assign to `@example/core`.
3. If none of the above, default to `@example/core`.

## Retrieved Lessons
- **CO-co06-h04**: Paths in `sdk/tests/` are assigned to `@example/quality`.
- **CO-co06-h15**: Paths in `sdk/tests/` with `v2` or `models` directories are assigned to `@example/core`.
- **CO-co06-h20**: Paths with `models` directory are assigned to `@example/core`.

## Execution Checklist
- **Check if path starts with `sdk/tests/`**: If yes, team is `@example/quality`.
- **Else, check for `v2` or `models` directories**: If found, team is `@example/core`.
- **Else, default to `@example/core`**.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).
- `sdk/tests/` paths override other conditions.
- Ensure filename suffix (e.g., `.py`) is only considered if no directory conditions apply.
- Current observations and environment feedback always override this skill.