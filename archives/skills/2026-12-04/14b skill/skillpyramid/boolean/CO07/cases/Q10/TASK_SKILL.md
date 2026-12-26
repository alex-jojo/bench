# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths using a structured condition hierarchy to assign ownership to the correct team, prioritizing specific directory patterns and file types.

## Possible Strategies
1. Check for paths starting with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) and assign to `@example/payments` unless overridden by later conditions.
2. If condition a is false but path starts with `sdk/tests/` (condition b), evaluate for generated/models + .py (conditions c/d/e/f) to assign to `@example/core`.
3. If none of the above apply, use default fallback to `@example/quality` or `@example/sdk-tooling`.

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Provides framework for ordered condition evaluation (a > b > c/d/e).
- **CO-co07-h12**: Highlights that `sdk/tests/` paths with `.py` files may map to `@example/core`, but only if condition a is false.
- **CO-co07-h04**: Emphasizes that `models` + `.py` may override condition a in some cases, but this requires further validation.
- **CO-co07-h17**: Confirms that condition a (payments module) takes precedence over test-specific markers like `v2` or `.test.ts`.

## Execution Checklist
1. **Check for condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - Yes → Assign `@example/payments` (priority 1).
   - No → Proceed to condition b.
2. **Check for condition b**: Does the path start with `sdk/tests/`?
   - Yes → Check for conditions c/d/e (generated, v2, models) and f (.py).
     - If any of c/d/e are true **and** f is true → Assign `@example/core`.
     - If none apply → Default to `@example/quality`.
   - No → Proceed to default.
3. **Default fallback**:
   - If none of the above apply, assign to `@example/sdk-tooling` or `@example/core` based on context.

## Cautions
- Strictly follow condition evaluation order (a > b > c/d/e).
- Avoid conflating directory depth with condition priority (e.g., `models` at any depth satisfies condition e).
- Verify that `@example/core` is only assigned when condition a is false and conditions c/d/e + f are true.
- Historical feedback may indicate exceptions (e.g., CO-co07-h12), but these require explicit rule updates.

Current observations and environment feedback always override this skill.