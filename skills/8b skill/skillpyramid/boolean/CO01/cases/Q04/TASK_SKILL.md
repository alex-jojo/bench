# Determine Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for SDK files based on path patterns using a priority-based decision tree.

## Possible Strategies
1. Check if the path starts with `sdk/tests/payments/` (condition a) → @example/payments
2. If not, check for presence of `models` directory (condition e) → @example/core
3. If neither, check if the path starts with `sdk/tests/` (condition b) → @example/quality
4. Default to @example/sdk-tooling if none match

## Retrieved Lessons
- Paths under `sdk/tests/payments/` (condition a) are owned by @example/payments
- Paths containing `models` directory (condition e) are owned by @example/core
- Test files in non-payments directories (condition b) follow the quality team rule
- Default fallback is @example/sdk-tooling for unmatched paths

## Execution Checklist
- Check if path starts with `sdk/tests/payments/` → if yes, return @example/payments
- Check if path contains `models` directory → if yes, return @example/core
- Check if path starts with `sdk/tests/` → if yes, return @example/quality
- If none match, return @example/sdk-tooling

## Cautions
- Conditions must be evaluated in strict order
- Default rule only applies when all prior conditions fail
- Test files in non-payments directories follow the quality team rule
- Avoid assuming directory structures not explicitly defined in conditions