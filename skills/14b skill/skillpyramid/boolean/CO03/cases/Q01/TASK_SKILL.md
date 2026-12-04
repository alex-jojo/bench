# Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file path using ordered condition evaluation and override rules for code ownership.

## Possible Strategies
Evaluate conditions in sequence: check for immediate 'payments' directory (a), then test directory prefix (b), then override rules for generated/v2/models (c,d,e). Use first matching condition to select team.

## Retrieved Lessons
- **CO-co03-h08**: Immediate 'payments' directory after `sdk/src/` or `sdk/tests/` maps to `@example/payments`.
- **CO-co03-h05**: Paths containing `generated`, `v2`, or `models` at any depth override to `@example/sdk-tooling`.
- **ordered-path-evaluation**: Conditions are evaluated in strict sequence (a → b → c → d → e → f) with first match taking precedence.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - For `sdk/src/orders/v2/generated/models/dispatch.py`, the directory after `sdk/src/` is `orders`, so condition a is false.
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - The path starts with `sdk/src/`, so condition b is false.
3. **Check override conditions (c, d, e)**:
   - **Condition c**: Does any directory component equal `generated`? Yes (`generated` is present).
   - **Condition d**: Does any directory component equal `v2`? Yes (`v2` is present).
   - **Condition e**: Does any directory component equal `models`? Yes (`models` is present).
   - Since condition c is true (generated is present), the override rule in **CO-co03-h05** applies, mapping to `@example/sdk-tooling`.
4. **Default**: If no conditions match, assign to `@example/core`.

## Cautions
- Default team (`@example/core`) applies only when no conditions match.
- Override rules for `generated`, `v2`, or `models` take precedence over general conditions.
- Must strictly follow condition evaluation order (a → b → c → d → e → f).

Current observations and environment feedback always override this skill.