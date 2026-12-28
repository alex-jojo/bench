# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns file paths to teams based on directory structure and filename rules with prioritized condition checks.

## Possible Strategies
1. Check if the path meets condition a (payments directory) first
2. If not, check condition b (sdk/tests/ prefix)
3. If not, check for generated, v2, or models directories at any depth
4. Apply first valid rule, defaulting to core if none apply

## Retrieved Lessons
- Prioritize condition a (payments directory) over other conditions
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)

## Execution Checklist
- Check if path starts with "sdk/tests/payments/" (condition a)
- If not, check if path starts with "sdk/tests/" (condition b)
- If not, check for "generated" directory (condition c)
- If not, check for "v2" directory (condition d)
- If not, check for "models" directory (condition e)
- If none apply, default to "@example/core"

## Cautions
- Conditions must be evaluated in strict priority order (a > b > c > d > e > default)
- Deeper directory components may influence c/d/e checks
- Filename extensions (e.g., .py) only affect condition f
- Current observations and feedback always override this skill