# Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns team ownership to files based on their path structure using a prioritized condition evaluation. The first matching condition determines the team label.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b) - this overrides payments module detection
2. If not, check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
3. If not, check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. If none match, default to `@example/core` for unclassified paths

## Retrieved Lessons
- **CO-co10-h16**: Test files in `sdk/tests/` directories are owned by `@example/quality` even if they contain `payments` subdirectories
- **co-co10-h14**: Paths starting with `sdk/tests/` prioritize `@example/quality` over other conditions
- **CO-co10-h07**: Payments directories in `sdk/tests/` are overridden by condition b
- **co-co10-h05**: `sdk/tests/` paths use condition b priority logic

## Execution Checklist
- **Check condition b first**: Does the path start with `sdk/tests/`?  
  - Yes → Team: `@example/quality` (condition b takes precedence)
  - No → Proceed to check condition a
- **Check condition a**: Is there a `payments` directory immediately after `sdk/src/` or `sdk/tests/`?  
  - Yes → Team: `@example/payments`
  - No → Proceed to check conditions c/d/e
- **Check conditions c/d/e**: Does any directory component equal `generated`, `v2`, or `models`?  
  - Yes → Team: `@example/sdk-tooling`
  - No → Default to `@example/core`

## Cautions
- Conditions must be evaluated in strict order (b > a > c/d/e > f)
- Default applies only when no conditions match
- Test files in `sdk/tests/payments/` directories still default to `@example/quality` due to condition b priority
- Avoid assuming nested `payments` directories override condition b

Current observations and environment feedback always override this skill.