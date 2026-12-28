# Code Owners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team that owns a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
2. If not, check if the directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, assign `@example/payments`.
3. If not, check for any directory component that is `generated` (c), `v2` (d), or `models` (e). If true, assign `@example/sdk-tooling`.
4. If none of the above, check if the filename ends with `.py` (f). If true, assign `@example/core`.
5. If none of the conditions are met, default to `@example/core`.

## Retrieved Lessons
- **CO-co02-h14**: Paths starting with `sdk/tests/` map to `@example/quality`.
- **CO-co02-h18**: Condition b (path starts with `sdk/tests/`) takes precedence over condition a (payments directory).
- **CO-co02-h03**: `generated/models/` directories under `sdk/tests/` are part of the `payments` team, but condition b overrides this.

## Execution Checklist
- Check if the path starts with `sdk/tests/`:
  - If yes, team is `@example/quality`.
- Else, check if the directory after `sdk/src/` or `sdk/tests/` is `payments`:
  - If yes, team is `@example/payments`.
- Else, check if any directory component is `generated`, `v2`, or `models`:
  - If yes, team is `@example/sdk-tooling`.
- Else, check if the filename ends with `.py`:
  - If yes, team is `@example/core`.
- Else, default to `@example/core`.

## Cautions
- Conditions are evaluated in strict order: `b > a > c/d/e > f`.
- `generated` directories may conflict with `sdk/tests/` paths, but condition b takes precedence.
- `.py` files may trigger condition f but only if other conditions fail.
- Always prioritize condition b (path starts with `sdk/tests/`) over other conditions when both are present.