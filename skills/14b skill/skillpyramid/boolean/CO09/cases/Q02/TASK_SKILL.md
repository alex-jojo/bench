# Path-to-Team Mapping with Condition Precedence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on hierarchical condition evaluation: payments module > tests path > generated/v2/models + .py > default

## Possible Strategies
Evaluate path conditions in strict order:
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments`
2. Check if path starts with `sdk/tests/`
3. Check for presence of `generated`, `v2`, or `models` directories AND `.py` filename
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **path-to-team-mapping-with-condition-precedence**: Ordered evaluation of conditions with explicit precedence (payments > tests > generated/v2/models + .py > default)
- **CO-co09-h05**: Paths with `v2` directory but non-.py files (like `.ts`) do not trigger `@example/sdk-tooling`
- **CO-co09-h19**: Only when `generated`, `v2`, and `models` are all present AND file is `.py` does `@example/sdk-tooling` apply
- **CO-co09-h03**: Paths starting with `sdk/tests/` map to `@example/quality` unless overridden by `payments` condition

## Execution Checklist
1. Split path on `/` and identify filename (`dispatch_codec.ts`)
2. Check if directory immediately after `sdk/src/` is `payments` → false (it's `orders`)
3. Check if path starts with `sdk/tests/` → false (it's `sdk/src/`)
4. Check for presence of `generated`, `v2`, or `models` directories:
   - `v2` is present (satisfies condition d)
   - Check if filename ends with `.py` → false (ends with `.ts`)
   - Combined condition (c/d/e + f) fails
5. No conditions matched → assign default `@example/core`

## Cautions
- Filename extension (.ts vs .py) affects condition 3 evaluation
- Default team assignment requires all conditions to be false
- Custom directories may require additional context not captured in conditions

Current observations and environment feedback always override this skill.