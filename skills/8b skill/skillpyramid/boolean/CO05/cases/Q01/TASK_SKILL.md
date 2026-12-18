# Codeowner Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership of a changed file based on its path using a prioritized set of conditions and a default fallback.

## Possible Strategies
1. **Check for payments directory (condition a)**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`.
2. **Check for tests directory (condition b)**: If the path starts with `sdk/tests/`, the team is `@example/core`.
3. **Check for generated, v2, or models directories (condition c/d/e)**: If any of these directories are present at any depth, the team is `@example/sdk-tooling`.
4. **Default to quality**: If none of the above conditions are met, the team is `@example/quality`.

## Retrieved Lessons
- **CO-co05-h08**: Paths starting with `sdk/tests/` (condition b) are assigned to `@example/core`.
- **CO-co05-h18**: Paths containing `generated` (condition c) are assigned to `@example/core`.
- **CO-co05-h14**: Paths containing `models` (condition e) are assigned to `@example/sdk-tooling`.
- **CO-co05-h10**: Paths with `payments` directory (condition a) are assigned to `@example/payments`.

## Execution Checklist
- **Check condition a**: Is the path `sdk/src/payments/` or `sdk/tests/payments/`? If yes, label as `@example/payments`.
- **Check condition b**: Does the path start with `sdk/tests/`? If yes, label as `@example/core`.
- **Check condition c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth? If yes, label as `@example/sdk-tooling`.
- **Default**: If none of the above, label as `@example/quality`.

## Cautions
- The skill assumes the repository's CODEOWNERS policy follows the specified conditions. If new patterns emerge, the conditions may need updating.
- The presence of `v2` (condition d) in the path may not always map to `@example/sdk-tooling` without additional validation.
- Paths with `generated` (condition c) may sometimes map to `@example/core` or `@example/payments` depending on other conditions, requiring careful evaluation.

Current observations and environment feedback always override this skill.