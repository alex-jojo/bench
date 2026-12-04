# SDK Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine code ownership for files in the `sdk/` directory using a priority-based evaluation of path components.

## Possible Strategies
Evaluate path components in strict priority order:
1. Check if the immediate subdirectory after `sdk/src/` or `sdk/tests/` is `payments`
2. Check if the path starts with `sdk/tests/`
3. Check for presence of `generated`, `v2`, or `models` directories at any depth
4. Default to `@example/quality` if no conditions match

## Retrieved Lessons
- CO-co11-h19: Default to `@example/quality` when no explicit rule matches
- CO-co11-h11: Use priority hierarchy for SDK file paths
- priority-based-path-to-team-mapping: Strict condition evaluation order (a > b > c/d/e > f)

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes → assign `@example/payments`
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes → check if any directory component is `generated`, `v2`, or `models` AND filename ends with `.py`
     - If yes → assign `@example/sdk-tooling`
3. **Check conditions c/d/e**: Does any directory component contain `generated`, `v2`, or `models`?
   - If yes → assign `@example/core`
4. **Default**: Assign `@example/quality`

## Cautions
- Generated/models paths may require additional context if default label is used
- Ensure correct evaluation order of conditions (a > b > c)
- Verify filename extension matches `.py` for condition b
- Do not assume `@example/core` applies to paths outside `sdk/`

Current observations and environment feedback always override this skill.