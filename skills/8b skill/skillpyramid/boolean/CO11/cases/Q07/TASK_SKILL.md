# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership categories based on structured path analysis and priority rules.

## Possible Strategies
1. Check if path matches condition a (payments directory)
2. Check if path matches condition b (tests directory)
3. Check for presence of generated/v2/models directories
4. Use default if no conditions apply

## Retrieved Lessons
- team-ownership-rules: Implements priority-based path evaluation for team assignment using strict condition ordering

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
- If not, check if path starts with `sdk/tests/` (condition b)
- If not, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e)
- If none match, use default team (@example/core)

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e → default
- No overlapping conditions are allowed; each path satisfies exactly one condition
- Filename extensions are irrelevant unless part of conditions c/d/e

Current observations and environment feedback always override this skill.