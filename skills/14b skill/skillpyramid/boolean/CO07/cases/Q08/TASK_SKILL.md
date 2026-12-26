# File Path to Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the owning team for a file path based on CODEOWNERS policy by evaluating directory patterns and path components.

## Possible Strategies
Evaluate conditions in order: 
1. Check if path matches payments module (a)
2. Check if path starts with sdk/tests/ (b)
3. Check if any directory component is generated, v2, or models (c/d/e)
4. Default to @example/core if none apply

## Retrieved Lessons
- "sdk-path-to-payments-team" for payments module detection (maps to @example/payments)
- "CO-co07-h02" for test suite detection (maps to @example/quality)
- "CO-co07-h05" for generated directory pattern (maps to @example/payments)
- "CO-co07-h18" for generated directory in sdk/src (maps to @example/core)
- "CO-co07-h06" for test suite fallback (maps to @example/quality)

## Execution Checklist
1. Split path on `/` and identify components
2. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If true, assign @example/payments
3. Check if path starts with `sdk/tests/` (condition b)
   - If true, assign @example/quality
4. Check if any directory component is `generated`, `v2`, or `models` (condition c/d/e)
   - If true, assign @example/sdk-tooling
5. If none apply, default to @example/core

## Cautions
- Must evaluate conditions in strict order (a → b → c/d/e)
- Default team assignment is @example/core if no conditions match
- Filenames ending in .ts may not trigger Python-specific conditions
- Conflicts between generated directory mapping (payments vs core) require contextual evaluation

Current observations and environment feedback always override this skill.