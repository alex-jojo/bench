# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership based on file path structure using predefined conditions.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b) - if true, assign to @example/quality.
2. If not, check for `generated` directory (condition c) - if true, assign to @example/sdk-tooling.
3. If not, check for `v2` directory (condition d) - if true, assign to @example/core.
4. If not, check for `models` directory (condition e) - if true, assign to @example/core.
5. If not, check if filename ends with `.py` (condition f) - if true, assign to @example/sdk-tooling.
6. If none match, default to @example/core.

## Retrieved Lessons
- **path-based-team-assignment**: Evaluates conditions in strict order (a > b > c > d > e > f).
- **CO-co09-h05**: Prioritizes `sdk/src/` and `sdk/tests/` directory structures.
- **CO-co09-h09**: Delegates to shared capability for generated directory detection.

## Execution Checklist
- **Check path starts with `sdk/tests/`**: Yes → Assign to @example/quality.
- **Check for `generated` directory**: Not applicable (condition b already matched).
- **Check for `v2` directory**: Not applicable (condition b already matched).
- **Check for `models` directory**: Not applicable (condition b already matched).
- **Check filename ends with `.py`**: Not applicable (condition b already matched).

## Cautions
- Conditions must be evaluated in strict order (a > b > c > d > e > f).
- `payments` directory must be immediately after `sdk/src/` or `sdk/tests/`.
- `generated`, `v2`, and `models` can occur at any depth.
- Filename extensions are secondary to directory structure.
- Current observations and environment feedback always override this skill.