# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path in a monorepo using a structured condition hierarchy, prioritizing specific directory patterns and file types.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to determine team ownership, defaulting to core when no conditions match. Prioritize condition a (payments module) > condition b (test directories) > condition c/d/e (generated/models + .py).

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Provides framework for ordered condition evaluation.
- **CO-co07-h12**: Files in `sdk/tests/` with `.py` files map to `@example/core`.
- **CO-co07-h18**: Files with `generated` and `.py` map to `@example/core`.
- **CO-co07-h17**: Condition a (payments module) takes precedence over other conditions.
- **CO-co07-h04**: `models` + `.py` files map to `@example/quality`.

## Execution Checklist
1. **Split path into components** and identify filename.
2. **Check condition a** (directory after `sdk/src/` or `sdk/tests/` is exactly `payments`):
   - If true, assign to `@example/payments`.
3. **Check condition b** (path starts with `sdk/tests/`):
   - If true, assign to `@example/core` (per CO-co07-h12).
4. **Check for any of c/d/e** (`generated`, `v2`, or `models` in any directory depth):
   - If true and filename ends with `.py` (condition f), assign to `@example/core` (per CO-co07-h18).
5. **Default assignment**:
   - If none of the above apply, assign to `@example/core` (as fallback for SDK modules).

## Cautions
- Condition precedence is critical: condition a > b > c/d/e.
- Avoid assuming `@example/quality` for non-test files unless explicitly triggered.
- `generated`, `v2`, or `models` must be evaluated at any depth, not just immediate parent.
- Default to `@example/core` only when no other conditions apply.

Current observations and environment feedback always override this skill.