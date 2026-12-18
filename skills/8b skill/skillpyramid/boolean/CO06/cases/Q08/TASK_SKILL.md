# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for a file path based on directory structure and filename patterns using prioritized rules.

## Possible Strategies
1. Split the file path into components and identify the filename
2. Check if the path matches condition **a** (payments directory directly after `sdk/src/` or `sdk/tests/`)
3. If not, check if the path starts with `sdk/tests/` (condition **b**)
4. If not, check if any directory component is `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**)
5. If none of the above, check if the filename ends with `.py` (condition **f**)

## Retrieved Lessons
- Priority order: payments directory > tests directory > generated/v2/models directories > filename suffix
- Conditions are evaluated in sequence, with the first true condition determining the team
- The filename suffix `.py` only triggers the default if none of the previous conditions are met

## Execution Checklist
- Split the path into components using `/` as the delimiter
- Verify the filename ends with `.py` if no other conditions are met
- Select the first matching condition from the prioritized ruleset
- Output the corresponding team label from the allowed options

## Cautions
- Conditions must be evaluated in the specified order
- The filename suffix `.py` only applies as a default when all previous conditions fail
- Assumes path components are properly split by `/` and directory names match exactly

Current observations and environment feedback always override this skill.