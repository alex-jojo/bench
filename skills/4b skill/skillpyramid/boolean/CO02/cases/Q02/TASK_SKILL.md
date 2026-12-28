# Codeowners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path based on prioritized conditions (b > a > c > d > e > f) to map to the correct team label.

## Possible Strategies
Evaluate path components against prioritized conditions. Check condition b (path starts with `sdk/tests/`) first. If met, assign `@example/quality`. Otherwise, check condition a (payments directory), then c (generated), d (v2), e (models), and finally f (.py filename) as a fallback.

## Retrieved Lessons
- If the path starts with `sdk/tests/`, the team is `@example/quality` (CO-co02-h15, CO-co02-h06, CO-co02-h10).
- Condition b overrides all other conditions when met.
- Paths with `generated/`, `v2/`, or `models/` directories do not override condition b if it is true (CO-co02-h15, CO-co02-h06).

## Execution Checklist
1. Split the file path into components.
2. Check if the path starts with `sdk/tests/`:
   - If true, label is `@example/quality`.
   - If false, proceed to next condition.
3. Check if the directory after `sdk/tests/` is `payments`:
   - If true, label is `@example/payments`.
   - If false, proceed to next condition.
4. Check if any directory component is `generated`:
   - If true, label is `@example/sdk-tooling`.
   - If false, proceed to next condition.
5. Check if any directory component is `v2`:
   - If true, label is `@example/sdk-tooling`.
   - If false, proceed to next condition.
6. Check if any directory component is `models`:
   - If true, label is `@example/sdk-tooling`.
   - If false, proceed to next condition.
7. Check if the filename ends with `.py`:
   - If true, label is `@example/sdk-tooling`.
   - If false, use default `@example/core`.

## Cautions
- Conditions must be evaluated in strict order. Condition b overrides all others when met.
- The presence of `generated/`, `v2/`, or `models/` directories does not override condition b if it is true.
- The default `@example/core` applies only when none of the conditions are met.
- Always prioritize condition b (path starts with `sdk/tests/`) as it is checked first.