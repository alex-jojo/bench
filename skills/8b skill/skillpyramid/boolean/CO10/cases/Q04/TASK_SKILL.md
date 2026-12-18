# SDK Team Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on directory structure and filename patterns according to CODEOWNERS policies.

## Possible Strategies
1. Check if the path contains `payments` directory immediately after `sdk/src/` or `sdk/tests/` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If neither, check for `generated`, `v2`, or `models` directory components (conditions c/d/e)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- Priority order: payments directory (a) > tests path (b) > generated/v2/models (c/d/e)
- The filename's .py extension (condition f) is irrelevant for team assignment
- Nested directory components must be evaluated across the entire path

## Execution Checklist
- Split the path into components using `/` as delimiter
- Check if any component immediately follows `sdk/src/` or `sdk/tests/` as `payments`
- Verify if the path starts with `sdk/tests/`
- Search for `generated`, `v2`, or `models` in any directory level
- Apply first matching condition in order a→b→c/d/e, default to core if none match

## Cautions
- Ensure path parsing correctly handles nested directories
- Maintain strict condition evaluation order to avoid misclassification
- The presence of `generated`/`models` directories does not override payments ownership when condition a is met

Current observations and environment feedback always override this skill.