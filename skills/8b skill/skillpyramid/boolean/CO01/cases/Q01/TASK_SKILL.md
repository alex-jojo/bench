# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path by evaluating conditions in sequence and applying the first matching rule from the CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. If none match, default to `@example/core`

## Retrieved Lessons
- **determine-payments-ownership**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` always map to `@example/payments` regardless of deeper directories
- **co-co01-h04**: `generated`, `v2`, or `models` directories map to `@example/sdk-tooling` if payments conditions aren't met
- **co-co01-h07**: Test files in `sdk/tests/payments/` follow payments ownership rules
- **co-co01-h13**: Payments module paths take precedence over all other conditions

## Execution Checklist
- **Check condition a**: Is the path starting with `sdk/src/payments/` or `sdk/tests/payments/`?
  - Yes → Return `@example/payments`
  - No → Proceed to next condition
- **Check condition b**: Does the path start with `sdk/tests/`?
  - Yes → Return `@example/quality`
  - No → Proceed to next condition
- **Check conditions c/d/e**: Does any directory component equal `generated`, `v2`, or `models`?
  - Yes → Return `@example/sdk-tooling`
  - No → Return `@example/core`

## Cautions
- Conditions must be evaluated in strict order (a > b > c/d/e)
- Deeper directory components like `v2` or `models` do not override shallower matches
- Test files in `sdk/tests/payments/` follow payments ownership rules despite being in tests directory
- Always verify the path structure matches the exact conditions before applying rules

Current observations and environment feedback always override this skill.