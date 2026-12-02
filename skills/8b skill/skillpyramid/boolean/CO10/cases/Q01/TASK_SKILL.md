# Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns team ownership to files based on their path structure using a prioritized condition evaluation.

## Possible Strategies
1. Check if path matches condition a (payments directory in sdk/src or sdk/tests)
2. Check if path matches condition b (starts with sdk/tests/)
3. Check for generated/v2/models directories (conditions c/d/e)
4. Use default if no conditions match

## Retrieved Lessons
- Paths matching condition a (sdk/src/payments/ or sdk/tests/payments/) directly map to @example/payments
- Condition a takes priority over generated/v2/models directories
- The filename extension only affects condition f (`.py` files)

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
- If condition a is met, return @example/payments
- If not, check if path starts with `sdk/tests/` (condition b)
- If condition b is met, return @example/quality
- If not, check for generated/v2/models directories (conditions c/d/e)
- If any of c/d/e are found, return @example/sdk-tooling
- If none of the above, return @example/core

## Cautions
- Condition a takes precedence over all other conditions
- Ensure correct order of condition evaluation
- Verify filename extensions for condition f (`.py` files)
- The presence of generated/v2/models directories does not override condition a

Current observations and environment feedback always override this skill.