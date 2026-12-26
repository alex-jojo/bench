# Team Assignment Based on Path Patterns

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on predefined conditions, ensuring the highest priority condition determines ownership.

## Possible Strategies
1. Split the file path into components using `/` as the delimiter
2. Check conditions in priority order:
   - Condition a: If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`
   - Conditions c/d/e: If any directory component is `generated`, `v2`, or `models` (at any depth), assign to `@example/core`
   - Condition b: If path starts with `sdk/tests/`, assign to `@example/quality`
   - Default: Assign to `@example/core` if none match

## Retrieved Lessons
- Prioritized condition matching from `co-team-assignment` skill
- `generated`, `v2`, and `models` directories trigger `@example/core` unless overridden
- `@example/payments` takes precedence over all other conditions when applicable

## Execution Checklist
- Split path into components: `sdk`, `src`, `payments`, `v1`, `generated`, `models`, `refund.ts`
- Check if path starts with `sdk/src/payments/` → **Yes**
- Apply condition a: Assign to `@example/payments`
- Skip lower-priority checks since higher-priority condition already matched

## Cautions
- Conditions must be evaluated in exact priority order
- Ensure path components are split correctly before analysis
- Verify that no higher-priority conditions are being inadvertently overridden

Current observations and environment feedback always override this skill.