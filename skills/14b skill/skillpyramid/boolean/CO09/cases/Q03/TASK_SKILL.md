# Path-to-Team Mapping with Condition Precedence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on hierarchical condition evaluation: payments module > tests path > generated/v2/models + .py > default

## Possible Strategies
Evaluate path components in strict order:
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If not, check for generated/v2/models directories and .py files (conditions c/d/e + f)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **path-to-team-mapping-with-condition-precedence**: Ordered evaluation of path conditions with explicit precedence rules
- **hierarchical-path-to-team-mapping-with-condition-precedence**: Abstract pattern for evaluating file paths through hierarchical condition precedence
- **CO-co09-h05**: Provisional skill for team assignment with generated/payments context

## Execution Checklist
1. **Check condition a**:
   - Split path on `/` → `["sdk", "tests", "payments", "v1", "generated", "codecs", "refund_codec.test.ts"]`
   - Directory immediately after `sdk/tests/` is `payments` → condition a is true
   - Assign `@example/payments` (no further checks needed)

2. **If condition a fails**, check condition b:
   - Path starts with `sdk/tests/` → assign `@example/quality`

3. **If neither a nor b apply**, check conditions c/d/e + f:
   - Any directory component is `generated`, `v2`, or `models` AND file ends with `.py` → assign `@example/sdk-tooling`

4. **Default**:
   - If none of the above conditions apply → assign `@example/core`

## Cautions
- Must strictly follow condition evaluation order: a → b → c/d/e+f → default
- Generated/v2/models directories at any depth and .py files require both conditions to be true simultaneously
- Condition a (payments module) always takes precedence over all other conditions
- File extensions like `.test.ts` do not trigger condition f (only `.py` files)

Current observations and environment feedback always override this skill.