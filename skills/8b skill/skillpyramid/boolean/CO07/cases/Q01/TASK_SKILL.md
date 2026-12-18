# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to SDK paths based on directory structure and filename patterns.

## Possible Strategies
1. Check if the path matches the payments directory rule (a)
2. Verify if the path starts with sdk/tests (b)
3. Detect presence of generated/v2/models directories (c/d/e)
4. Default to quality team if none apply

## Retrieved Lessons
- Paths under `sdk/src/payments/` or `sdk/tests/payments/` are owned by `@example/payments`
- Paths starting with `sdk/tests/` are owned by `@example/quality`
- Paths containing `generated`, `v2`, or `models` directories are owned by `@example/sdk-tooling`
- All other paths default to `@example/quality`

## Execution Checklist
- Check if path starts with `sdk/tests/` (condition b)
- If not, check for `generated`, `v2`, or `models` directories (conditions c/d/e)
- If none apply, default to `@example/quality`

## Cautions
- Conditions must be evaluated in strict order: payments directory > tests prefix > tooling directories > default
- Filename extensions do not influence ownership
- Nested directories must be evaluated for all conditions

Current observations and environment feedback always override this skill.