# Codeowners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path satisfies condition a (directory after `sdk/src/` or `sdk/tests/` is `payments`).
2. If not, check condition b (path starts with `sdk/tests/`).
3. If not, check for directories `generated`, `v2`, or `models` at any depth.
4. If none apply, use the default team `@example/sdk-tooling`.

## Retrieved Lessons
- **CO-co10-h07**: Paths starting with `sdk/tests/payments/` always map to `@example/payments`.
- **CO-co10-h13**: Directories like `generated` or `models` may override, but only if higher-priority conditions (like `payments`) are not met.
- **CO-co10-h06**: The presence of `v2` directories prioritizes `@example/sdk-tooling`.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - Yes → Assign `@example/payments`.
- **Else check condition b**: Does the path start with `sdk/tests/`?  
  - Yes → Assign `@example/quality`.
- **Else check for `generated`, `v2`, or `models`**: Any of these directories at any depth?  
  - Yes → Assign `@example/sdk-tooling`.
- **Else**: Use default `@example/core`.

## Cautions
- Conflicting examples (e.g., `sdk/tests/payments/...` labeled as `sdk-tooling`) may require re-evaluation of condition priorities.
- Ensure the path is parsed correctly according to the rules. Always prioritize `payments` when applicable.
- The presence of `generated` or `models` does not override condition a if it is met.
Current observations and environment feedback always override this skill.