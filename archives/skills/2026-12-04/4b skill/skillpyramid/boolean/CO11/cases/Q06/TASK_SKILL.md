# determine-team-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file based on its path, prioritizing the `payments` directory immediately after `sdk/src/` or `sdk/tests/`.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition b). If true, assign team `@example/quality`.
2. If the path contains a `models` directory (condition e), assign team `@example/sdk-tooling`.
3. If the path starts with `sdk/tests/payments/` (condition a), assign team `@example/payments`.
4. If none of the above, assign the default team `@example/core`.

## Retrieved Lessons
- **CO-co11-h06**: Prioritizes `sdk/tests/` paths and checks for `generated`/`v2` directories.
- **CO-co11-h15**: Assigns `@example/payments` if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.
- **CO-co11-h10**: Uses `payments-module-identifier` for paths starting with `sdk/tests/`.

## Execution Checklist
- Check if the path starts with `sdk/tests/`:
  - Yes → Assign `@example/quality`.
  - No → Check if the path contains `models` directory:
    - Yes → Assign `@example/sdk-tooling`.
    - No → Check if the path starts with `sdk/tests/payments/`:
      - Yes → Assign `@example/payments`.
      - No → Assign `@example/core`.

## Cautions
- Ensure conditions are evaluated in order. Ambiguous paths may require default fallback.
- Do not override `payments` directory checks if they are present.
- The `payments` directory must be the immediate child of `sdk/src/` or `sdk/tests/` for `@example/payments` to apply.