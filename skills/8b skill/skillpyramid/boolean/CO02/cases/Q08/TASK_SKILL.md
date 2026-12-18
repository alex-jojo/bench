# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on a prioritized evaluation of directory and filename patterns.

## Possible Strategies
1. Split the path into components using `/` as the delimiter
2. Check conditions in priority order:
   a. If path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to `@example/payments`
   b. If path starts with `sdk/tests/` but not `sdk/tests/payments/` → assign to `@example/quality`
   c/d/e. If any directory component is `generated`, `v2`, or `models` → assign to `@example/sdk-tooling`
   d. Default → assign to `@example/core`
3. Return the first matching team label

## Retrieved Lessons
- Prioritize condition a (payments directories) over condition b (general tests)
- Evaluate all conditions even if multiple apply (but use first match)
- The presence of `models` directory component (condition e) takes precedence over filename extensions

## Execution Checklist
- Verify path starts with `sdk/tests/payments/` → select `@example/payments`
- Confirm no higher-priority conditions apply before using lower-priority rules
- Ensure directory components are evaluated at all depths (not just immediate parent)

## Cautions
- Do not use filename extensions (.ts/.py) for classification
- Conditions must be evaluated in exact priority order
- The `models` directory component (condition e) overrides all other conditions except a and b

Current observations and environment feedback always override this skill.