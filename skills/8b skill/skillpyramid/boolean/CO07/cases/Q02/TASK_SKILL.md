# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify SDK file ownership by applying directory structure and filename rules to determine the correct CODEOWNERS team.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → assign to `@example/payments`
2. If not, check if the path starts with `sdk/tests/` (condition b) → assign to `@example/quality`
3. If not, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e) → assign to `@example/sdk-tooling`
4. Default to `@example/quality` if none of the above conditions apply

## Retrieved Lessons
- Prioritize `payments` directory checks over `tests` prefix and tooling directories
- Use strict condition ordering to ensure correct team assignment
- Tooling directories (`generated`, `v2`, `models`) are secondary to `tests` prefix

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  → For `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py`, this is **false**
- **Check condition b**: Does the path start with `sdk/tests/`?  
  → For `sdk/tests/orders/v1/generated/codecs/test_dispatch_codec.py`, this is **true** → Assign to `@example/quality`
- **Check condition c/d/e**: Are any directories `generated`, `v2`, or `models`?  
  → `generated` is present, but condition b already applies
- **Default**: If all conditions fail, assign to `@example/quality` (already applied)

## Cautions
- Conditions are evaluated in strict order: payments > tests prefix > tooling directories
- Filename extensions (e.g., `.py`) do not influence ownership
- Nested directories must be evaluated for all conditions
- Ensure the path is correctly split and analyzed at all directory levels

Current observations and environment feedback always override this skill.