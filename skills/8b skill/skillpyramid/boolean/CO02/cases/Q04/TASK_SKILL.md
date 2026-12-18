# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on a prioritized evaluation of directory and filename patterns.

## Possible Strategies
1. Parse the file path into directory components
2. Check conditions in priority order: 
   - Condition a: Path starts with `sdk/src/payments/` or `sdk/tests/payments/`
   - Condition b: Path starts with `sdk/tests/` (but not `sdk/tests/payments/`)
   - Conditions c/d/e: Any directory component is `generated`, `v2`, or `models`
3. Map the first true condition to the appropriate team

## Retrieved Lessons
- Prioritized condition evaluation framework from team-ownership-rules
- Directory components must be evaluated in full path context
- File extensions are not considered in this logic

## Execution Checklist
- Split path into components: `sdk`, `src`, `payments`, `v1`, `custom`, `models`, `refund.py`
- Check if path starts with `sdk/src/payments/` → satisfies condition a
- Since condition a is true, skip other conditions
- Assign to @example/payments team

## Cautions
- Conditions must be evaluated in exact priority order
- Ensure path parsing correctly handles nested directories
- Do not consider file extensions for team assignment

Current observations and environment feedback always override this skill.