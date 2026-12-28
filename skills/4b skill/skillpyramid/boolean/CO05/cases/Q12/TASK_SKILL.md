# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for file paths in SDK source/test directories using prioritized condition checks.

## Possible Strategies
1. Check if the path meets condition a (payments directory) first
2. If not, check condition b (sdk/tests/) 
3. If not, check condition c (generated directory)
4. If not, check condition d (v2 directory)
5. If not, check condition e (models directory)
6. If none, use default team

## Retrieved Lessons
- Condition priority order: a > b > c > d > e > default
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)

## Execution Checklist
- Check if directory after sdk/src/ is exactly payments (condition a)
- If not, check if path starts with sdk/tests/ (condition b)
- If not, check if any directory component is exactly generated (condition c)
- If not, check if any directory component is exactly v2 (condition d)
- If not, check if any directory component is exactly models (condition e)
- If none, use default team (@example/core)

## Cautions
- Conditions must be evaluated in strict priority order
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met

Current observations and environment feedback always override this skill.