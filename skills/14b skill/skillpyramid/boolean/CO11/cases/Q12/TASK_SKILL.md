# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and metadata in a prioritized hierarchy

## Possible Strategies
Evaluate path components in strict order: 
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
2. If not, check if path starts with `sdk/tests/` (condition b)
3. If not, check for any directory component containing `generated`, `v2`, or `models` (conditions c/d/e)
4. Default to `@example/core` if no conditions match

## Retrieved Lessons
- From `hierarchical-path-to-team-assignment`: Condition a takes precedence over all other conditions
- From `CO-co11-h05`: Condition a maps to `@example/payments` when true
- From `CO-co11-h15`: Even with `v2`/`generated` in payments directories, condition a takes precedence unless explicitly overridden
- From `CO-co11-h07`: Condition b (test paths) with `v2`/`models` maps to `@example/core`, but this does not apply to src paths

## Execution Checklist
1. Split path on `/` and identify filename
2. Check if directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`:
   - If true, assign `@example/payments` (condition a)
3. Else check if path starts with `sdk/tests/`:
   - If true, assign `@example/quality` (condition b)
4. Else check if any directory component is `generated`, `v2`, or `models`:
   - If true, assign `@example/sdk-tooling` (conditions c/d/e)
5. Else check if filename ends with `.py`:
   - If true, assign `@example/core` (condition f)
6. Default to `@example/core` if none match

## Cautions
- Condition a strictly overrides all other conditions when true
- The presence of `v2`/`models` in payments directories does not override condition a
- Only evaluate lower conditions when higher priority conditions are false
- The `.py` extension (condition f) is only evaluated when no other conditions match

Current observations and environment feedback always override this skill.