# Path-to-Team Mapping with Condition Precedence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on hierarchical condition evaluation: payments module > tests path > generated/v2/models + .py > default

## Possible Strategies
Evaluate path conditions in strict order:
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If not, check for generated/v2/models directories and .py extension (conditions c/d/e + f)
4. If none match, use default team

## Retrieved Lessons
- "path-to-team-mapping-with-condition-precedence" provides condition precedence framework: payments module > tests path > generated/v2/models + .py > default
- "hierarchical-path-to-team-mapping-with-condition-precedence" establishes abstract evaluation pattern with strict hierarchical order
- "CO-co09-h12" confirms paths starting with `sdk/tests/` and containing `v2` or `models` should be assigned to `@example/quality`
- "CO-co09-h03" explicitly states paths starting with `sdk/tests/` map to `@example/quality` regardless of other components

## Execution Checklist
1. Split the path on `/` and identify filename
2. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`:
   - If true → assign `@example/payments`
3. Else if path starts with `sdk/tests/`:
   - If true → assign `@example/quality`
4. Else if any directory component is `generated`, `v2`, or `models` AND filename ends with `.py`:
   - If true → assign `@example/sdk-tooling`
5. Else default to `@example/core`

## Cautions
- Must strictly follow condition evaluation order (a > b > c/d/e+f > default)
- Default team assignment requires explicit fallback logic
- Generated/v2/models check must consider any depth directory matches
- Do not assume `v2` or `models` override `sdk/tests/` paths

Current observations and environment feedback always override this skill.