# Team Assignment by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign teams to file paths using a rule-based approach with delegated path analysis.

## Possible Strategies
1. Check if the path meets condition a (directory after `sdk/src/` is `payments`) → false.
2. Check if the path starts with `sdk/tests/` → false.
3. Check if any directory component is `generated` → false.
4. Check if any directory component is `v2` → false.
5. Check if any directory component is `models` → false.
6. Check if filename ends with `.py` → false.

Since none of the conditions are met, apply the default team: `@example/core`.

## Retrieved Lessons
- CO-co06-h13: Evaluates conditions in order and delegates to core logic.
- CO-co06-h15: Uses reusable path-evaluation skill for team assignment.
- CO-co06-h01: Delegates team assignment logic to the team-assignment-by-path skill.

## Execution Checklist
- Split the path into components: `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`.
- Check for `payments` directory after `sdk/src/` → false.
- Check if path starts with `sdk/tests/` → false.
- Check for `generated`, `v2`, or `models` directories → false.
- Check if filename ends with `.py` → false.
- Apply default team: `@example/core`.

## Cautions
- Default logic may require further clarification.
- Ensure conditions are evaluated in order.
- The default team is `@example/core` when no conditions are met.