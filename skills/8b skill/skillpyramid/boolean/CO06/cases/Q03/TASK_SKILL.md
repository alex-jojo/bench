# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership according to CODEOWNERS policy by evaluating path conditions in priority order.

## Possible Strategies
1. Check if path matches payments directory (a) or tests directory (b)
2. If not, check for generated/v2/models directories (c/d/e)
3. If not, check filename suffix (f)
4. Default to core team if none match

## Retrieved Lessons
- Priority order: payments directory > tests directory > generated/v2/models directories > filename suffix
- Conditions are evaluated sequentially - earlier conditions override later ones
- The filename suffix `.py` only triggers the default if none of the previous conditions are met

## Execution Checklist
- Split path into components and identify filename
- Check if path matches condition a (payments directory directly after `sdk/src/` or `sdk/tests/`)
- If not, check if path starts with `sdk/tests/` (condition b)
- If neither a nor b apply, scan all directory components for `generated`, `v2`, or `models` (conditions c/d/e)
- If none found, check if filename ends with `.py` (condition f)
- Default to `@example/core` if all previous conditions fail

## Cautions
- Conditions must be evaluated in exact priority order
- The filename suffix check (f) only applies if all prior conditions fail
- Ensure path components are correctly split and analyzed at all depths

Current observations and environment feedback always override this skill.