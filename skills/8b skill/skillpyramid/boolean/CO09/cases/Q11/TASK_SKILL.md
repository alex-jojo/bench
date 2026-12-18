# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership in the SDK repository using hierarchical directory conditions and filename patterns.

## Possible Strategies
1. Check if path matches `sdk/src/payments/` or `sdk/tests/payments/` (payments team)
2. If not, check if path starts with `sdk/tests/` (quality team)
3. If not, check for `generated`, `v2`, or `models` directories (sdk-tooling team)
4. If none, check if filename ends with `.py` (core team)

## Retrieved Lessons
- Paths under `sdk/tests/payments/` always map to `@example/payments` regardless of deeper directories
- Conditions are evaluated in strict order: a > b > (c/d/e) > f
- `.py` files default to `@example/core` only if no other conditions apply

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select `@example/payments`
- If not, check if path starts with `sdk/tests/` → if yes, select `@example/quality`
- If not, check any directory component for `generated`, `v2`, or `models` → if found, select `@example/sdk-tooling`
- If none of the above, check if filename ends with `.py` → if yes, select `@example/core`

## Cautions
- Conditions are evaluated in strict order; higher-priority conditions override lower-priority ones
- The presence of `v2` or `generated` directories only matters if previous conditions fail
- Always verify the path matches the expected condition pattern before selecting a team

Current observations and environment feedback always override this skill.