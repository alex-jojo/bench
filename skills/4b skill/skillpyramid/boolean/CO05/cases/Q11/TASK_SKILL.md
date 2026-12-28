# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership based on file path structure using prioritized conditions. Evaluates whether a file path under sdk/tests/ should be assigned to @example/quality or another team.

## Possible Strategies
1. Check if the path starts with "sdk/tests/" (condition b)
2. If not, check for "generated" directory (condition c)
3. If not, check for "v2" directory (condition d)
4. If not, check for "models" directory (condition e)
5. If none match, default to @example/core

## Retrieved Lessons
- When paths start with sdk/tests/, assign to @example/quality (CO-co05-h13)
- Conditions must be evaluated in strict priority order (a > b > c > d > e > default)
- "generated" and "models" directories do not override condition a

## Execution Checklist
- Check if path starts with "sdk/tests/" → if true, assign to @example/quality
- If not, check if "generated" directory exists at any depth
- If not, check if "v2" directory exists at any depth
- If not, check if "models" directory exists at any depth
- If none match, assign to @example/core

## Cautions
- Conditions must be evaluated in strict order (a > b > c > d > e > default)
- "generated" and "models" directories do not override condition a
- Default applies only when none of the conditions are met
- Current observations and environment feedback always override this skill