# Codeowners Path Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path by evaluating directory structure and filename patterns against predefined conditions.

## Possible Strategies
1. Split the path into components and identify the filename.
2. Check if the path starts with `sdk/tests/` (condition b) - this maps to `@example/quality`.
3. If condition b is not met, check for a `payments` directory immediately after `sdk/src/` or `sdk/tests/` (condition a) - this maps to `@example/payments`.
4. If neither condition a nor b applies, check for the presence of `generated`, `v2`, or `models` directories (conditions c, d, e) which may influence team ownership.
5. If no conditions match, use the default team `@example/core`.

## Retrieved Lessons
- Paths starting with `sdk/tests/` (condition b) are consistently mapped to `@example/quality` (CO-co07-h02, CO-co07-h06, CO-co07-h14).
- Condition b takes precedence over other conditions (CO-co07-h06).
- Paths under `sdk/tests/payments` (condition a) are mapped to `@example/payments` (CO-co07-h15).
- `generated` directories (condition c) do not reliably map to `@example/sdk-tooling` (CO-co07-h18).

## Execution Checklist
- **Check condition b first**: Does the path start with `sdk/tests/`?  
  - If yes → Team: `@example/quality` (highest priority).
- **If condition b fails**, check condition a:  
  - Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
    - If yes → Team: `@example/payments`.
- **If conditions a and b fail**, check for `generated` (c), `v2` (d), or `models` (e) directories at any depth:  
  - These may influence team ownership but are secondary to conditions a and b.
- **If no conditions match**, default to `@example/core`.

## Cautions
- Conditions are evaluated in strict order; earlier conditions override later ones.
- Paths may satisfy multiple conditions, but only the first matching one determines ownership.
- The default team (`@example/core`) is only used when no conditions are met.
- `generated` directories (condition c) do not reliably map to `@example/sdk-tooling` and require further evaluation.

Current observations and environment feedback always override this skill.