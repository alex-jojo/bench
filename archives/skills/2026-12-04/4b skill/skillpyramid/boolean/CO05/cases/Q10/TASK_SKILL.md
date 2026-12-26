# Payments Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path based on its directory structure according to the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with "sdk/tests/payments/" (condition a). If true, assign to @example/payments.
2. If condition a is false, check if the path starts with "sdk/tests/" (condition b). If true, assign to @example/quality.
3. If conditions 1 and 2 are false, check for "generated", "v2", or "models" in any directory component (conditions c/d/e). If true, assign to @example/sdk-tooling.
4. If none of the above conditions are met, assign to @example/core.

## Retrieved Lessons
- Prioritize condition a (payments directory after sdk/tests/) over other conditions.
- "generated", "v2", and "models" directories do not override condition a if present.
- The path "sdk/tests/payments/v1/custom/models/test_refund.py" satisfies condition a directly.

## Execution Checklist
- [Check] Does the path start with "sdk/tests/payments/"? → Yes (current path: sdk/tests/payments/v1/custom/models/test_refund.py)
- [Assign] Team: @example/payments

## Cautions
- Conditions are evaluated in strict order: a → b → c/d/e → default.
- Avoid over-reliance on directory depth for conditions c, d, e.
- Current observations and environment feedback always override this skill.