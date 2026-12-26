# Team Assignment Based on Path Patterns

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on prioritized conditions that reflect the repository's CODEOWNERS policy.

## Possible Strategies
1. Split the path into components and identify the filename
2. Check if the path starts with `sdk/tests/payments/` (condition a) - this takes precedence
3. If condition a is not met, check for `generated`, `v2`, or `models` directories (condition c/d/e)
4. If none of the above, check if the path starts with `sdk/tests/` (condition b)
5. Default to `@example/core` if no conditions are met

## Retrieved Lessons
- Condition a (payments directory in sdk/src or sdk/tests) always overrides other conditions
- The presence of `generated`, `v2`, or `models` directories maps to `@example/core` unless condition a is met
- `@example/payments` takes precedence over all other conditions when applicable

## Execution Checklist
- Split the path into components: `sdk`, `tests`, `payments`, `v2`, `custom`, `models`, `refund.test.ts`
- Verify the immediate directory after `sdk/tests/` is exactly `payments` (condition a is satisfied)
- Confirm no higher-priority conditions are present
- Return `@example/payments` as the owning team

## Cautions
- Conditions must be evaluated in strict order: a → c/d/e → b → default
- Ensure path splitting is accurate - the filename is `refund.test.ts` (not ending with .py)
- The presence of `v2` and `models` directories does not override condition a

Current observations and environment feedback always override this skill.