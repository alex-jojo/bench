# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify SDK file paths into team ownership categories based on directory structure and filename patterns.

## Possible Strategies
1. Parse the file path into directory components
2. Check conditions in strict order:
   - Check for payments directory (a)
   - Check for tests prefix (b)
   - Check for tooling directories (c/d/e)
   - Default to quality (f)
3. Map first matching condition to team ownership

## Retrieved Lessons
- Use directory structure analysis and filename patterns to determine team ownership
- Conditions must be evaluated in strict order: payments directory > tests prefix > tooling directories > default
- Filename extensions (e.g., .ts) are part of the path analysis
- Nested directories must be evaluated for all conditions

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → label `@example/payments`
- If not, check if path starts with `sdk/tests/` → label `@example/quality`
- If not, check if any directory component is `generated`, `v2`, or `models` → label `@example/sdk-tooling`
- If none of the above, default to `@example/quality`

## Cautions
- Conditions must be evaluated in strict order
- Default team applies only if no conditions match
- Filename extensions (e.g., `.ts`) are part of the path analysis
- Nested directories must be evaluated for all conditions

Current observations and environment feedback always override this skill.