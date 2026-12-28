# Team Assignment by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory and filename patterns using a rule-based approach.

## Possible Strategies
1. Check if the path matches condition a: the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. If true, assign `@example/payments`.
2. If condition a is not met, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
3. If neither a nor b apply, check for the presence of `generated` (condition c), `v2` (condition d), or `models` (condition e) directories at any depth. These override lower-priority conditions.
4. If none of the above apply, default to `@example/core`.

## Retrieved Lessons
- **CO-co06-h13**: Evaluates path components against conditions a, b, c, d, e, f in order, prioritizing `payments` directories.
- **CO-co06-h05**: Delegates team assignment logic to a reusable skill, ensuring conditions are checked in strict order.
- **CO-co06-h15**: Uses a reusable path-evaluation skill to determine team ownership based on directory and filename patterns.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`? If yes, assign `@example/payments`.
- **Check condition b**: Does the path start with `sdk/tests/`? If yes, assign `@example/quality`.
- **Check conditions c, d, e**: Are there `generated`, `v2`, or `models` directories at any depth? If yes, assign the corresponding team (e.g., `@example/sdk-tooling` for `generated`, `@example/core` for `v2`, or `@example/payments` for `models`).
- **Default**: If none of the above apply, assign `@example/core`.

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e → default.
- `generated`, `v2`, and `models` directories override lower-priority conditions when present.
- The default applies only when no conditions are met.
- Always prioritize condition a over other conditions, as it directly matches the `payments` directory in the path.