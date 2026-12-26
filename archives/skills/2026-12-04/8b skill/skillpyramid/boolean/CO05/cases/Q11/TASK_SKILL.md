# Codeowner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path contains a `payments` directory immediately after `sdk/src/` or `sdk/tests/` (condition a).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If not, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e).
4. If none of the above, default to the team owning `.py` files (`@example/core`).

## Retrieved Lessons
- **Condition a**: Paths under `sdk/tests/payments/` map to `@example/payments` (CO-co05-h04, CO-co05-h10).
- **Condition b**: Paths starting with `sdk/tests/` map to `@example/quality` (CO-co05-h13, CO-co05-h17).
- **Condition c/d/e**: Paths with `generated`, `v2`, or `models` directories map to `@example/sdk-tooling` (CO-co05-h18).
- **Default**: If none of the conditions apply, the team is `@example/core` (CO-co05-h15).

## Execution Checklist
- **Check condition a**: Is the path under `sdk/tests/payments/`? If yes, assign `@example/payments`.
- **Check condition b**: Does the path start with `sdk/tests/`? If yes, assign `@example/quality`.
- **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models`? If yes, assign `@example/sdk-tooling`.
- **Default**: If none of the above, assign `@example/core`.

## Cautions
- **Condition order is critical**: Earlier conditions override later ones. For example, `sdk/tests/` (condition b) takes precedence over `generated` (condition c).
- **Generated/v2/models directories**: These only apply if previous conditions are false.
- **.py files**: The default rule applies only if all conditions are false.
- **Ambiguity**: Conflicting examples (e.g., CO-co05-h15) suggest potential inconsistencies, but the evaluation order must follow the stated rules.

Current observations and environment feedback always override this skill.