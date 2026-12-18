# File Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on directory structure and filename conventions.

## Possible Strategies
1. **Check for Payments Directory (Condition a)**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to @example/payments.
2. **Check for v2 Directory (Condition d)**: If any directory component is exactly `v2`, assign to @example/payments.
3. **Check for Models Directory (Condition e)**: If any directory component is exactly `models`, assign to @example/quality.
4. **Check for Generated Directory (Condition c)**: If any directory component is exactly `generated`, assign to @example/sdk-tooling.
5. **Check for Tests Root (Condition b)**: If the path starts with `sdk/tests/`, assign to @example/quality.
6. **Default**: If none of the above conditions match, assign to @example/core.

## Retrieved Lessons
- **team-ownership**: Use directory structure patterns to determine ownership with priority rules. Conditions are evaluated in strict order, with earlier conditions overriding later ones. Special handling for `v2` directories that override default behavior.

## Execution Checklist
- **Split the path** into components and identify the filename.
- **Check condition a** (payments directory). If true, select @example/payments.
- **If condition a is false**, check **condition d** (v2 directory). If true, select @example/payments.
- **If condition d is false**, check **condition e** (models directory). If true, select @example/quality.
- **If condition e is false**, check **condition c** (generated directory). If true, select @example/sdk-tooling.
- **If condition c is false**, check **condition b** (tests root). If true, select @example/quality.
- **If all conditions are false**, select @example/core as the default.

## Cautions
- Conditions must be evaluated in strict order; earlier conditions override later ones.
- Filename extensions (like .test.ts) are not directly used for team assignment.
- Special handling for `v2` directories that override default behavior.
- Ensure directory components are evaluated at all depths for conditions c, d, and e.

Current observations and environment feedback always override this skill.