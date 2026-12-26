# Hierarchical Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map file paths to repository teams using a strict order of conditions (a, b, c/d/e) with fallback to default, as defined by the CODEOWNERS policy.

## Possible Strategies
Evaluate path components in order: check for immediate `payments` directory (condition a), then check if path starts with `sdk/tests/` (condition b) and contains `generated`/`v2` (condition c/d), then check for `models` and `.py` (condition e/f). Assign the first matching team label.

## Retrieved Lessons
- **hierarchical-path-team-assignment-framework**: Provides structure for evaluating path conditions in strict order (a > b > c/d/e).
- **path-based-team-assignment-logic**: Confirms condition precedence: a → b → c/d/e → default.
- **CO-co01-h10**: Indicates paths with `generated` and `sdk/tests/` may map to `@example/quality` if `v2` is present, but not otherwise.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes → `@example/payments`
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes, check for `generated` or `v2` at any depth (condition c/d)
     - If yes → `@example/quality`
3. **Check condition e/f**: Does the path contain `models` at any depth AND end with `.py`?
   - If yes → `@example/sdk-tooling`
4. **Default**: If none apply → `@example/core`

## Cautions
- Condition precedence is strict: a > b > c/d/e > default.
- `generated` alone (without `v2`) does not trigger `@example/quality`.
- `models` and `.py` together may override `@example/core` if no higher conditions match.
- Avoid assuming `models` alone implies `@example/sdk-tooling` without `.py` suffix.

Current observations and environment feedback always override this skill.