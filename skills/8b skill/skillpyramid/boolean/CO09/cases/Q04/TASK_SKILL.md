# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map file paths to team ownership using hierarchical directory conditions and filename patterns.

## Possible Strategies
1. Split the file path into components and evaluate conditions in priority order
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
3. If not, check if the path starts with `sdk/tests/` but not `sdk/tests/payments/` (condition b)
4. If not, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e)
5. If none match, check if the filename ends with `.py` (condition f)
6. Use the first matching condition to select the team

## Retrieved Lessons
- Paths under `sdk/src/payments/` or `sdk/tests/payments/` always map to `@example/payments` regardless of deeper directories
- `generated` directories trigger `@example/sdk-tooling` but only if higher-priority conditions aren't met
- `.py` files default to `@example/core` only when no other conditions apply

## Execution Checklist
- Split the path into components using `/` as delimiter
- Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select `@example/payments`
- If not, check if the path starts with `sdk/tests/` → if yes, select `@example/quality`
- If not, check if any directory component is `generated`, `v2`, or `models` → if yes, select `@example/sdk-tooling`
- If none of the above, check if the filename ends with `.py` → if yes, select `@example/core`

## Cautions
- Conditions must be evaluated in strict order: a > b > (c/d/e) > f
- Paths under `sdk/tests/payments/` always map to `@example/payments` even if other conditions might apply
- Filename extensions are only considered when no directory conditions match

Current observations and environment feedback always override this skill.