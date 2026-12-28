# Team Assignment by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns teams to file paths based on directory and filename patterns using a reusable evaluation skill.

## Possible Strategies
Evaluate the file path against the defined conditions in order. If a condition is met, assign the corresponding team. Otherwise, use the default team.

## Retrieved Lessons
- CO-co06-h13: Evaluates path conditions in order, checking for `sdk/tests/`, `generated`, `v2`, and `.py` files.
- CO-co06-h15: Uses a reusable path-evaluation skill to determine team ownership.
- CO-co06-h01: Delegates team assignment logic to the team-assignment-by-path skill.

## Execution Checklist
1. Split the file path into components: `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts`.
2. Check if the path starts with `sdk/tests/` (condition b). Yes, it does.
3. Since condition b is true, the team is determined by this condition.
4. The team label for paths starting with `sdk/tests/` is `@example/quality`.

## Cautions
- Ensure the path is parsed correctly and conditions are evaluated in the specified order.
- If the path contains `generated`, `v2`, or `models` directories, they may override lower-priority conditions, but in this case, condition b takes precedence.
- The default team (`@example/core`) applies only when no conditions are met.