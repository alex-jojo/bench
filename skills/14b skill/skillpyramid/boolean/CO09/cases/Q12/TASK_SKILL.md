# Path-to-Team Mapping with Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on hierarchical condition evaluation: payments module > tests path > generated/v2/models + .py > default

## Possible Strategies
Evaluate path conditions in strict order:
1. Check for payments module (immediate directory after `sdk/src/` or `sdk/tests/` is exactly `payments`)
2. Check if path starts with `sdk/tests/`
3. Check for generated/v2/models directories at any depth AND file ends with `.py`
4. Default to `@example/core` if none apply

## Retrieved Lessons
- From **path-to-team-mapping-with-condition-precedence**: Conditions must be evaluated in strict hierarchical order with explicit precedence rules
- From **hierarchical-path-to-team-mapping-with-condition-precedence**: Payments module condition takes precedence over all other conditions
- From **CO-co09-h05**: Paths containing `v2` at any depth are assigned to `@example/sdk-tooling` when combined with `.py` files
- From **CO-co09-h19**: Condition 3 requires all of `generated`, `v2`, and `models` AND `.py` to trigger `@example/sdk-tooling`
- From **CO-co09-h09**: Default to `@example/core` when none of the conditions apply

## Execution Checklist
1. Split the path on `/` and identify the filename (`dispatch_codec.ts`)
2. Check if the directory immediately after `sdk/src/` is exactly `payments` (false for `orders`)
3. Check if the path starts with `sdk/tests/` (false for `sdk/src/`)
4. Check for any directory component matching `generated`, `v2`, or `models` (only `v1` found)
5. Check if the filename ends with `.py` (false for `.ts`)
6. If none of the above conditions apply, assign the default label `@example/core`

## Cautions
- Strictly follow condition evaluation order: a → b → (c/d/e + f) → default
- Filename extensions like `.ts` may affect condition 3 evaluation if `.py` is part of the condition set
- `v1` directories do not trigger any condition unless explicitly defined
- Default assignment should only be used when no other conditions match

Current observations and environment feedback always override this skill.