# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a given file path based on structured directory patterns and naming conventions.

## Possible Strategies
Evaluate the path against ordered conditions (a, b, and c/d/e) to determine team ownership:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If not, check for presence of `generated`, `v2`, or `models` directories (conditions c/d/e).
4. Default to `@example/core` if none apply.

## Retrieved Lessons
- **CO-co09-h02**: Paths starting with `sdk/tests/payments/` map to `@example/core` (e.g., `sdk/tests/payments/v1/custom/models/refund.test.ts`).
- **CO-co09-h13**: Paths under `sdk/src/payments` or `sdk/tests/payments` map to `@example/payments` if condition a is met.
- **CO-co09-h07**: Paths under `sdk/tests/` with `generated`, `v2`, or `models` directories map to `@example/quality`.
- **CO-co09-h14**: Paths starting with `sdk/tests/` map to `@example/quality` unless overridden by other conditions.

## Execution Checklist
1. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If **yes**, assign to `@example/payments` (as per CO-co09-h13).
   - If **no**, proceed to condition b.
2. **Check Condition b**: Does the path start with `sdk/tests/`?
   - If **yes**, assign to `@example/core` (as per CO-co09-h02).
   - If **no**, proceed to condition c/d/e.
3. **Check Condition c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?
   - If **yes**, assign to `@example/quality` (as per CO-co09-h07).
   - If **no**, use default `@example/core`.

## Cautions
- Strictly follow the evaluation order: condition a > b > c/d/e > default.
- Conflicting examples (e.g., `@example/core` vs. `@example/payments` for `sdk/tests/payments/`) require prioritizing the most specific condition (a) over general rules.
- Default to `@example/core` only if no conditions apply, as per the task's fallback logic.

Current observations and environment feedback always override this skill.