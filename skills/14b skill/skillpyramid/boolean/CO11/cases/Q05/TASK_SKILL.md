# Codeowners Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path using a strict priority hierarchy of conditions.

## Possible Strategies
Evaluate path components in priority order: 
1. Check if path starts with `sdk/src/payments` or `sdk/tests/payments` (condition a)
2. Check if path starts with `sdk/tests/` (condition b)
3. Check for presence of `generated`, `v2`, or `models` in any directory depth (conditions c/d/e)
4. Default to `@example/quality` if no conditions match

## Retrieved Lessons
- CO-co11-h19: Default to @example/quality for sdk/src/ paths without payments
- CO-co11-h11: Use priority hierarchy for SDK files with models/v2
- CO-co11-h08: Handle custom/models paths with priority-based logic

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments` or `sdk/tests/payments`? 
   - If yes → assign `@example/payments` and stop evaluation
   - If no → proceed

2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes → proceed to check for generated/v2/models with .py files
   - If no → proceed

3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?
   - If yes → assign `@example/core` and stop evaluation
   - If no → proceed

4. **Default assignment**: Assign `@example/quality` as fallback

## Cautions
- Do not assume filename extensions affect ownership
- Verify condition order matters for evaluation
- Default label `@example/quality` requires further investigation if used
- Paths under `sdk/src/` with `v2`/`models` but not `payments` map to `@example/core`

Current observations and environment feedback always override this skill.