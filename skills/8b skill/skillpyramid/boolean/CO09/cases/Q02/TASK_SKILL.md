# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team ownership for a file path by evaluating directory structure and filename patterns against predefined conditions.

## Possible Strategies
1. Check if the path matches the payments directory condition (a)
2. If not, check if the path starts with sdk/tests/ (b)
3. If neither, check for v2 directory component (d)
4. Default to @example/core if none of the above apply

## Retrieved Lessons
- Payments directory checks (condition a) take priority over other conditions
- Paths containing v2 directories (condition d) are assigned to @example/sdk-tooling
- Test paths (condition b) are assigned to @example/quality
- Default to @example/core if no conditions apply

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ (condition a)
- If not, check if path starts with sdk/tests/ (condition b)
- If neither, check if any directory component is exactly v2 (condition d)
- If none of the above, default to @example/core

## Cautions
- Conditions must be evaluated in strict order: a > b > d
- V2 directories (d) override payments checks but are secondary to test paths (b)
- Ensure the path is split into directory components for accurate evaluation
- The filename extension (condition f) is only considered if all other conditions fail

Current observations and environment feedback always override this skill.