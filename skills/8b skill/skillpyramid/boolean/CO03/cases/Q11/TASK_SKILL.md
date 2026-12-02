# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct team based on hierarchical path patterns and evaluation order.

## Possible Strategies
1. Check if the path matches condition a (payments directory)
2. Check if the path matches condition b (tests root directory)
3. Check if any directory component matches condition c (generated), d (v2), or e (models)
4. Default to condition f (filename ends with .py) if no other conditions match

## Retrieved Lessons
- Apply ordered path conditions to select team ownership as defined in sdk-team-ownership-rules
- Conditions are evaluated in strict order (a → b → c/d/e → f)
- No directory or file name assumptions beyond explicit patterns

## Execution Checklist
- Verify path starts with `sdk/tests/` (condition b) - This path does match
- Confirm no higher-priority conditions are met (condition a not satisfied)
- Check for directory components matching generated/v2/models (not required here)
- Default to .py file handling if all conditions fail (not needed in this case)

## Cautions
- Assumes the CODEOWNERS policy follows the specified path patterns
- May need adjustment for nested directory structures beyond immediate parent directories
- Conditions are evaluated in strict order - higher-priority conditions override lower ones

Current observations and environment feedback always override this skill.