# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to a file based on its path structure using predefined conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, assign to `@example/payments`.
2. If condition a is false, check for a `generated` directory component (condition c). If true, assign based on deeper directory structure.
3. If condition c is false, check for `v2` or `models` directory components (conditions d/e). If true, assign accordingly.
4. If all conditions fail, default to `@example/core`.

## Retrieved Lessons
- **path-based-team-assignment**: Core logic for evaluating path components against conditions.
- **CO-co09-h16**: Ensures strict order of condition evaluation (a > c > d/e).
- **CO-co09-h17**: Validates that `payments` must be immediately after `sdk/src/` or `sdk/tests/`.

## Execution Checklist
- [ ] Split path into components (e.g., `["sdk", "src", "payments", "v1", "generated", ...]`)
- [ ] Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if true, return `@example/payments`
- [ ] If not, check for `generated` in any directory → if true, evaluate deeper structure
- [ ] If `generated` is present, check for `v2` or `models` → if true, return appropriate team
- [ ] If no conditions met, return `@example/core`

## Cautions
- Always evaluate conditions in strict order (a > c > d/e).
- Avoid over-reliance on `generated` alone; prioritize `payments` directory position.
- Ensure `payments` is immediately after `sdk/src/` or `sdk/tests/` for condition a.
- Filename extensions (e.g., `.ts`) are secondary to directory structure.
- Conflict resolution: If multiple conditions apply, use the first true condition in the hierarchy.