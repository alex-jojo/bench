# Path-to-Team Mapping with Condition Precedence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on hierarchical condition evaluation: payments module > tests path > generated/v2/models + .py > default

## Possible Strategies
Evaluate path components in strict order: check for payments module first, then test paths, then generated/v2/models directories, finally default to core team

## Retrieved Lessons
- **path-to-team-mapping-with-condition-precedence**: Ordered evaluation of path conditions with explicit precedence rules (condition a > condition b > condition c/d/e + f > default)
- **hierarchical-path-to-team-mapping-with-condition-precedence**: Abstract pattern for hierarchical condition precedence (payments module takes precedence over test paths, which take precedence over generated/v2/models + .py, which take precedence over default)
- **CO-co09-h03**: Confirms that paths starting with `sdk/tests/` map to `@example/quality` unless overridden by condition a (payments module)
- **CO-co09-h05**: Confirms that paths containing `v2` at any depth are assigned to `@example/sdk-tooling` only when no higher conditions apply

## Execution Checklist
1. **Check condition a** (directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`):
   - If true → assign `@example/payments`
2. **Else check condition b** (path starts with `sdk/tests/`):
   - If true → assign `@example/quality`
3. **Else check conditions c/d/e + f** (any directory component is `generated`, `v2`, or `models` AND file ends with `.py`):
   - If true → assign `@example/sdk-tooling`
4. **Else default** → assign `@example/core`

## Cautions
- Must strictly follow condition evaluation order; later conditions must not override earlier matches
- Default only applies when all conditions fail
- Condition a (payments module) always takes precedence over condition b (test path)
- Generated/v2/models directories only trigger `@example/sdk-tooling` when combined with `.py` files and no higher conditions apply

Current observations and environment feedback always override this skill.