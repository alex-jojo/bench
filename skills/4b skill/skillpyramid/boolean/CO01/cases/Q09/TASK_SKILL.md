# File Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path by applying the specified path interpretation rules and conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/...` (condition a). If true, assign `@example/payments`.
2. Check if the path starts with `sdk/tests/` (condition b). If true, apply deeper directory analysis.
3. Check for a `generated` directory (condition c). If true, assign `@example/sdk-tooling`.
4. Check for a `v2` directory (condition d). If true, assign `@example/core`.
5. Check for a `models` directory (condition e). If true, assign `@example/core`.
6. Check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
7. Default to `@example/core` if none of the conditions are met.

## Retrieved Lessons
- **CO-co01-h20**: Path starting with `sdk/tests/` triggers condition b, but in this case, condition a is satisfied first.
- **CO-co01-h19**: Path analysis skill confirms condition a takes precedence over condition b.
- **file-path-team-determination**: Systematic evaluation of conditions in order ensures correct team assignment.

## Execution Checklist
- Split the path into components. The last component is the filename.
- Check if the directory immediately after `sdk/tests/` is `payments` (condition a). If true, assign `@example/payments`.
- If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, apply deeper directory analysis.
- If condition b is false, check for a `generated` directory (condition c). If true, assign `@example/sdk-tooling`.
- If condition c is false, check for a `v2` directory (condition d). If true, assign `@example/core`.
- If condition d is false, check for a `models` directory (condition e). If true, assign `@example/core`.
- If condition e is false, check if the filename ends with `.py` (condition f). If true, assign `@example/core`.
- If none of the conditions are met, default to `@example/core`.

## Cautions
- Conditions must be evaluated in strict order. Do not assume multiple conditions apply simultaneously.
- Verify the path structure against all rules. For example, `sdk/tests/payments/v1/generated/models/test_refund.py` satisfies condition a and should be assigned to `@example/payments`.
- Current observations and environment feedback always override this skill.