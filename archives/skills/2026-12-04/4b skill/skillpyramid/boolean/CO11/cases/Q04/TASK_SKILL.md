# File Path Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file based on its path, following the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path meets condition a (payments directory after `sdk/src/` or `sdk/tests/`).
2. If not, check if the path starts with `sdk/tests/` (condition b).
3. If neither, check for directory components matching `generated`, `v2`, or `models` (conditions c, d, e).
4. If none apply, default to `@example/core`.

## Retrieved Lessons
- **CO-co11-h15**: Prioritizes `payments` directory immediately after `sdk/src/` or `sdk/tests/` for `@example/payments`.
- **CO-co11-h14**: Assigns `@example/payments` when the path starts with `sdk/src/payments/`.
- **CO-co11-h10**: Uses `payments-module-identifier` for paths starting with `sdk/tests/`.

## Execution Checklist
1. Split the path into components. The last component is the filename.
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a). If true, assign `@example/payments`.
3. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
4. If conditions a and b are false, check if any directory component is `generated` (c), `v2` (d), or `models` (e). If any are true:
   - If `models` is present, assign `@example/sdk-tooling`.
   - If `generated` or `v2` is present, assign `@example/quality`.
5. If none of the above apply, assign `@example/core`.

## Cautions
- Ensure conditions are evaluated in order. Verify that directory components are checked at any depth, not just immediate parents.
- The filename ending in `.py` (condition f) is only relevant if no other conditions are met.
- The `payments` directory must be the immediate child of `sdk/src/` or `sdk/tests/` for condition a to apply.
- Use the `payments-module-identifier` skill for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
- The `models` directory in the path (condition e) overrides other conditions if it is present.