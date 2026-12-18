# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on hierarchical condition evaluation.

## Possible Strategies
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a) → @example/payments
2. If not, check if the path starts with `sdk/tests/` (condition b) → @example/quality
3. If not, check for any directory component being `generated`, `v2`, or `models` (conditions c/d/e) → @example/sdk-tooling
4. Default to @example/core if none of the above conditions are met

## Retrieved Lessons
- **CO-co03-h04**: Confirms condition a (payments directory) maps to @example/payments and overrides other conditions.
- **CO-co03-h08**: Validates that condition a takes precedence over other conditions, even when other directories like `v2` are present.
- **CO-co03-h16**: Demonstrates that condition c (generated directory) can override other conditions, but this requires explicit verification against the condition priority rules.
- **CO-co03-h02**: Indicates that `v2` directories (condition d) may override condition a in some cases, but this is not part of the three ordered conditions and should be treated as an exception.

## Execution Checklist
1. **Check condition a**: Split the path into components. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, label as @example/payments.
2. **Check condition b**: If the path starts with `sdk/tests/`, label as @example/quality.
3. **Check conditions c/d/e**: If any directory component is `generated`, `v2`, or `models`, label as @example/sdk-tooling.
4. **Default**: If none of the above conditions apply, label as @example/core.

## Cautions
- Condition evaluation order is critical. Always prioritize condition a over other conditions.
- `generated`, `v2`, and `models` directories (conditions c/d/e) may override other conditions but should be verified against the priority rules.
- The presence of `v2` (condition d) is not part of the three ordered conditions and should not be assumed to override condition a unless explicitly confirmed.
- Avoid assuming that `generated` or `models` directories automatically map to @example/sdk-tooling; verify against the full condition hierarchy.

Current observations and environment feedback always override this skill.