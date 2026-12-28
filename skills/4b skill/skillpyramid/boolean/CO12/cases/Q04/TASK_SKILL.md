# Determine File Team by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using specific conditions and defaults.

## Possible Strategies
Evaluate the file path against conditions a, b, c in order. If none are met, apply the default team.

## Retrieved Lessons
- Lessons from CO-co12-h19 (generated directory): If a directory component is `generated`, the team is `@example/core`.
- Lessons from CO-co12-h15 (payments directory): If the directory after `sdk/src/` is `payments`, the team is `@example/payments`.
- Lessons from CO-co12-h04 (default application): If none of the three conditions are met, the default team is `@example/sdk-tooling`.

## Execution Checklist
1. Split the path into components. The last component is the filename.
2. Check if the directory immediately after `sdk/src/` is `payments` (condition a). If true, assign `@example/payments`.
3. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
4. Check if any directory component is `generated` (condition c). If true, assign `@example/core`.
5. If none of the above conditions are met, apply the default team `@example/sdk-tooling`.

## Cautions
- Ensure conditions are checked in order (a, b, c) and defaults are applied when no conditions are met.
- The presence of `v2` or `models` in the path does not override the conditions unless explicitly defined.
- The default team (`@example/sdk-tooling`) applies only when no other conditions are satisfied.