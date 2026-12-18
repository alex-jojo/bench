# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on prioritized directory and filename patterns.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → @example/payments
2. If not, check if the path starts with `sdk/tests/` (condition b) → @example/quality
3. If not, check for `generated`, `v2`, or `models` directories (conditions c/d/e) → @example/sdk-tooling
4. If not, check if the filename ends with `.py` (condition f) → @example/core
5. Default to @example/core if none of the above conditions are met

## Retrieved Lessons
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` always map to @example/payments (condition a)
- The presence of `v2` directories does not override condition a when payments is explicitly in the path
- `generated`, `v2`, and `models` directories typically map to @example/sdk-tooling but only when condition a is not satisfied
- `.py` files are only relevant for condition f when no other conditions apply

## Execution Checklist
- Split the path into components and identify the directory structure
- Check condition a first: is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
- If condition a is true, select @example/payments immediately
- If condition a is false, check condition b: does the path start with `sdk/tests/`?
- If condition b is true, select @example/quality
- If neither a nor b is true, check for any `generated`, `v2`, or `models` directories (at any depth)
- If any of these directories are found, select @example/sdk-tooling
- If none of the above conditions are met, check if the filename ends with `.py` (condition f)
- If condition f is true, select @example/core
- If all conditions fail, default to @example/core

## Cautions
- Always prioritize condition a over other conditions when payments is explicitly in the path
- Do not assume `v2` directories override condition a unless condition a is not satisfied
- Verify the entire directory structure for `generated`, `v2`, or `models` when condition a is not met
- Avoid using condition f (.py files) as the primary determinant unless all other conditions fail

Current observations and environment feedback always override this skill.