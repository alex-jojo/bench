# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for file paths under SDK directories using prioritized path analysis conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b)
2. If not, check for `generated` directories (condition c)
3. If not, check for `v2` directories (condition d)
4. If not, check for `models` directories (condition e)
5. Default to `@example/core` if none match

## Retrieved Lessons
- Priority order: a → b → c → d → e → default
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)

## Execution Checklist
- Check if path starts with `sdk/tests/` → if true, assign to @example/quality
- If not, check for any directory containing "generated" → if true, assign to @example/sdk-tooling
- If not, check for any directory containing "v2" → if true, assign to @example/core
- If not, check for any directory containing "models" → if true, assign to @example/core
- If none match, assign to @example/core

## Cautions
- Conditions must be evaluated in strict priority order
- "generated" and "models" directories do not override condition a
- Filename extensions only affect condition f (not team assignment)
- Default applies only when none of the conditions are met
- Current observations and environment feedback always override this skill