# File Ownership Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in a repository based on path patterns and CODEOWNERS policy.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) and map to team labels using the following logic:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for presence of `generated`, `v2`, or `models` at any depth (condition c/d/e)
4. If none apply, use default `@example/core`

## Retrieved Lessons
- **CO-co06-h16**: Files in `sdk/src/payments/` or `sdk/tests/payments/` map to `@example/payments` regardless of deeper subdirectories.
- **CO-co06-h04**: Paths starting with `sdk/tests/` map to `@example/quality` (contradicted by CO-co06-h08, but supported by feedback semantics).
- **CO-co06-h19**: Paths starting with `sdk/tests/` and containing `generated` map to `@example/core`.

## Execution Checklist
1. **Parse the file path** into components: `sdk/tests/orders/v1/custom/models/dispatch.test.ts`
2. **Check condition a**:
   - Does the directory immediately after `sdk/src/` or `sdk/tests/` equal `payments`?
   - `orders` ≠ `payments` → ❌ Condition a fails
3. **Check condition b**:
   - Does the path start with `sdk/tests/`?
   - ✅ Yes → Assign to `@example/quality` (per CO-co06-h04)
4. **If condition b fails**, check for presence of `generated`, `v2`, or `models` at any depth (condition c/d/e):
   - This path contains `models` → ✅ Condition e is true, but condition b takes precedence
5. **If no conditions match**, default to `@example/core`

## Cautions
- **Condition order matters**: a > b > c/d/e. Even if `models` is present, condition b takes precedence.
- **Conflicting rules**: CO-co06-h04 and CO-co06-h08 suggest different mappings for `sdk/tests/` paths. Feedback semantics confirm `@example/quality` is correct for condition b.
- **Default fallback**: Only use `@example/core` when no conditions a–e are met.

Current observations and environment feedback always override this skill.