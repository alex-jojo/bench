# Path-to-Team Mapping with Condition Precedence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on hierarchical condition evaluation: payments module > tests path > generated/v2/models + .py > default

## Possible Strategies
Evaluate path conditions in strict order:
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check for any directory component being `generated`, `v2`, or `models` AND file ends with `.py` (conditions c/d/e + f)
4. Default to `@example/core` if all conditions fail

## Retrieved Lessons
- From `path-to-team-mapping-with-condition-precedence`: Condition a (payments module) always takes precedence over other conditions
- From `hierarchical-path-to-team-mapping-with-condition-precedence`: Condition evaluation must follow strict hierarchical order: a → b → c/d/e+f → default
- From `CO-co09-h03`: Paths starting with `sdk/tests/` map to `@example/quality` unless overridden by condition a
- From `CO-co09-h19`: Generated/v2/models directories only trigger `@example/sdk-tooling` when combined with .py files and no higher conditions apply

## Execution Checklist
1. Split path on `/` and identify filename: `refund.ts`
2. Check if directory immediately after `sdk/src/` is `payments`:
   - Path: `sdk/src/payments/v2/generated/models/refund.ts`
   - Condition a is satisfied (directory after `sdk/src/` is `payments`)
3. Since condition a is true, assign `@example/payments` immediately
4. No need to evaluate lower conditions as condition a takes precedence
5. Confirm file extension is `.ts` (not `.py`), but this is irrelevant due to condition a being true

## Cautions
- Strictly follow condition evaluation order: condition a must be checked first
- Default assignment to `@example/core` should only occur when all conditions explicitly fail
- Condition b (tests path) only applies when condition a is false
- Generated/v2/models directories only trigger `@example/sdk-tooling` when combined with .py files and no higher conditions apply

Current observations and environment feedback always override this skill.