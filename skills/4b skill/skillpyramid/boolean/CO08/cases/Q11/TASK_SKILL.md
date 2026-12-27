# File Team Ownership Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and filename rules.

## Possible Strategies
Evaluate the file path against the six conditions in order. If none apply, use the default team assignment.

## Retrieved Lessons
- **CO-co08-h01**: If the path contains `v2`, the team is `@example/core`.
- **CO-co08-h15**: If the path starts with `sdk/tests/`, the team is `@example/quality`.
- **CO-co08-h02**: Use directory structure analysis to determine team ownership.

## Execution Checklist
1. **Check for `payments` directory**: The path is `sdk/src/orders/...`, so this condition is not met.
2. **Check for `sdk/tests/` prefix**: The path starts with `sdk/src/`, so this condition is not met.
3. **Check for `generated` directory**: The path does not contain `generated`, so this condition is not met.
4. **Check for `v2` directory**: The path contains `v1`, not `v2`, so this condition is not met.
5. **Check for `models` directory**: The path does not contain `models`, so this condition is not met.
6. **Check for `.py` filename**: The filename is `dispatch_codec.ts`, so this condition is not met.

Since none of the conditions apply, the default team is used. Based on the path structure under `sdk/src/` and the absence of any specific conditions, the default team is `@example/core`.

## Cautions
- Ensure conditions are evaluated in order (a > b > c > d > e > f).
- The default team selection requires contextual judgment.
- The default team is `@example/core` when none of the conditions are met.