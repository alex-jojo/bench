# Team Assignment Based on Path Patterns

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on predefined conditions, ensuring the highest priority condition determines ownership.

## Possible Strategies
1. Parse the file path into components and check for the presence of key directories
2. Evaluate conditions in priority order: 
   - Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (payments team)
   - Check for any directory components being `generated`, `v2`, or `models` (core team)
   - Check if the path starts with `sdk/tests/` (quality team)
   - Default to core team if no conditions match

## Retrieved Lessons
- Prioritized condition evaluation: payments directory takes precedence over all other conditions
- Generated/v2/models directories at any depth trigger core team ownership
- Tests directories trigger quality team ownership
- Default fallback is core team ownership

## Execution Checklist
- Split the path into components using `/` as delimiter
- Check if any component is exactly `payments` immediately after `sdk/src/` or `sdk/tests/`
- If not, check if any component is `generated`, `v2`, or `models` (at any depth)
- If not, check if path starts with `sdk/tests/`
- If none match, default to `@example/core`

## Cautions
- Assumes standard directory structure; may need adjustment for non-standard layouts
- Conditions are evaluated in strict order: payments → generated/v2/models → tests → default
- The presence of `generated`, `v2`, or `models` in any directory level triggers `@example/core` unless overridden by a higher-priority condition

Current observations and environment feedback always override this skill.