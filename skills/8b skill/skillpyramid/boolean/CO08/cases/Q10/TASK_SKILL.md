# File Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path patterns against predefined conditions in a prioritized order.

## Possible Strategies
1. Check if path starts with `sdk/tests/` (condition b)
2. If not, detect presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
3. If none found, confirm filename ends with `.py` (condition f)
4. Assign team based on first true condition

## Retrieved Lessons
- Use directory structure analysis to identify team ownership patterns
- Prioritize conditions in the order specified in the task definition

## Execution Checklist
- Check if path starts with `sdk/tests/` (condition b)
- If true, assign to `@example/quality`
- If false, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
- If none found, confirm filename ends with `.py` (condition f)
- Assign team based on first true condition

## Cautions
- Conditions must be evaluated in strict order
- Generated/v2/models directories at any depth trigger the same team
- .py files default to core team unless other conditions apply

Current observations and environment feedback always override this skill.