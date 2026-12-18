# File Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by applying directory structure and filename patterns to select the correct team from [@example/payments, @example/quality, @example/sdk-tooling, @example/core].

## Possible Strategies
1. Check if path matches payments module rule (a)
2. Check for v2 directory marker (d)
3. Check for models directory marker (e)
4. Check for generated directory marker (c)
5. Check if path is in tests directory (b)
6. Default to core if none of the above conditions match

## Retrieved Lessons
- Use directory structure patterns and filename conventions to determine team ownership
- Conditions are evaluated in strict order; earlier conditions override later ones
- Special handling for `v2` directories that override default behavior

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → assign to @example/payments
- If not, check for directory component `v2` → assign to @example/payments
- If not, check for directory component `models` → assign to @example/quality
- If not, check for directory component `generated` → assign to @example/sdk-tooling
- If not, check if path starts with `sdk/tests/` → assign to @example/quality
- Default to @example/core if none of the above conditions match

## Cautions
- Default team selection depends on repository-specific CODEOWNERS policy which may vary
- Conditions are evaluated in strict order; earlier conditions override later ones
- Filename extensions (like .ts) are not directly used for team assignment

Current observations and environment feedback always override this skill.