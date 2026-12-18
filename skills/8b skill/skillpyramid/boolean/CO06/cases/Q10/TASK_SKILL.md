# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership based on path conditions in a prioritized order.

## Possible Strategies
1. Check if the path matches condition **a** (payments directory directly after `sdk/src/` or `sdk/tests/`)
2. If not, check if the path starts with `sdk/tests/` (condition **b**)
3. If neither, check for `generated`, `v2`, or `models` directory components (conditions **c**, **d**, or **e**)
4. If all directory conditions fail, check if the filename ends with `.py` (condition **f**)

## Retrieved Lessons
- Prioritize payments directory ownership over tests directory
- Evaluate conditions in strict priority order
- Filename suffix is only checked after all directory conditions

## Execution Checklist
- Check if path starts with `sdk/tests/payments/` (condition a)
- If not, check if path starts with `sdk/tests/` (condition b)
- If neither, check for presence of `generated`, `v2`, or `models` in any directory component (conditions c/d/e)
- If all directory conditions fail, check if filename ends with `.py` (condition f)

## Cautions
- Conditions must be evaluated in the specified order
- The filename suffix `.py` only triggers the default if none of the previous conditions are met
- The presence of `v2` or `models` directories does not override payments directory ownership

Current observations and environment feedback always override this skill.