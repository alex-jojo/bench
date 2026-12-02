# CO-co06-h06: Team Assignment for Payments Directory

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path using prioritized directory and filename rules.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (condition a). If true, assign to `@example/payments`.
2. If not, check if the path contains a `models` directory (condition e). If true, assign to `@example/core`.
3. If not, check for `v2` directory (condition d). If true, assign to `@example/core`.
4. If not, check for `generated` directory (condition c). If true, assign to `@example/sdk-tooling`.
5. If not, check if the filename ends with `.py` (condition f). If true, assign to `@example/core`.
6. If none apply, default to `@example/core`.

## Retrieved Lessons
- **CO-co06-h06**: Prioritizes `sdk/src/payments/` paths for `@example/payments`.
- **CO-co06-h20**: Handles `models` directories by defaulting to `@example/core`.
- **CO-co06-h11**: Ensures `sdk/src/payments/` overrides other conditions.

## Execution Checklist
- Split the path into components starting from `sdk/src/`.
- Check if the immediate directory is `payments` (a). If true, return `@example/payments`.
- If not, check for any `models` directory component (e). If true, return `@example/core`.
- If not, check for `v2` directory (d). If true, return `@example/core`.
- If not, check for `generated` directory (c). If true, return `@example/sdk-tooling`.
- If not, check if filename ends with `.py` (f). If true, return `@example/core`.
- If none apply, return `@example/core`.

## Cautions
- Ensure the path is split correctly and prioritized rules are followed.
- `payments` directories under `sdk/src/` always override other conditions.
- `models` directories trigger `@example/core` unless `payments` is present.
- `.py` files only override if no other conditions apply.
- Current observations and environment feedback always override this skill.