# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team ownership to a file path based on structured conditions and default fallbacks.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to @example/payments
2. If not, check if the path starts with `sdk/tests/` → assign to @example/quality
3. If not, check for presence of `generated`, `v2`, or `models` directories at any depth → assign to @example/sdk-tooling
4. If none of the above, assign to @example/core

## Retrieved Lessons
- team-ownership-rules: Implements priority-based condition evaluation for team determination using:
  - Condition a: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments
  - Condition b: Paths starting with `sdk/tests/` → @example/quality
  - Condition (c OR d OR e): Paths containing `generated`, `v2`, or `models` directories → @example/sdk-tooling
  - Default: All other paths → @example/core

## Execution Checklist
- Split the path into components and identify the filename
- Evaluate conditions in order:
  - Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? → If yes, select @example/payments
  - Does the path start with `sdk/tests/`? → If yes, select @example/quality
  - Does the path contain `generated`, `v2`, or `models` at any depth? → If yes, select @example/sdk-tooling
  - If none of the above, select @example/core
- Validate team assignment aligns with priority order

## Cautions
- Conditions must be evaluated in strict order (a > b > c/d/e)
- 'generated', 'v2', and 'models' directories can appear at any depth in the path
- Filename extensions (e.g., .py) are not part of the conditions
- The default rule applies only if all conditions are false

Current observations and environment feedback always override this skill.