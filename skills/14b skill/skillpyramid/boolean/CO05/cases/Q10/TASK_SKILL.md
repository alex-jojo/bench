# Hierarchical Path Evaluation for Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for files in `sdk/src` or `sdk/tests` based on prioritized path analysis using conditions a > b > (c/d/e + f).

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If neither, check for any directory component matching `generated`, `v2`, or `models` AND filename ends with `.py` (conditions c/d/e + f)

## Retrieved Lessons
- CO-co05-h04: Prioritize paths starting with `sdk/tests/payments/` for `@example/payments` assignment
- CO-co05-h18: Consider generated/v2/models directories and .py files as secondary conditions
- CO-co05-h19: Evaluate test paths with models directory using shared evaluation framework

## Execution Checklist
1. Split path on `/` and identify filename
2. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`
   - If true, assign `@example/payments` and stop evaluation
3. If not, check if path starts with `sdk/tests/`
   - If true, proceed to check for generated/v2/models directories
4. Check if any directory component is `generated`, `v2`, or `models` AND filename ends with `.py`
   - If true, assign based on these conditions
5. If none match, use default assignment

## Cautions
- Always evaluate condition a first (payments directory check)
- Do not let nested directories override the immediate payments directory
- Verify that .py file check only applies when no higher conditions are met
- Ensure correct prioritization: payments > test paths > generated/v2/models

Current observations and environment feedback always override this skill.