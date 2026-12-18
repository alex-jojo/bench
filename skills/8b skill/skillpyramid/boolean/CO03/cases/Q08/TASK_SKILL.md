# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on hierarchical condition evaluation.

## Possible Strategies
1. **Check condition a first**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments` (highest priority).
2. **Check condition b**: If the path starts with `sdk/tests/` but doesn't meet condition a, assign to `@example/quality`.
3. **Check conditions c/d/e**: If the path contains `generated`, `v2`, or `models` directories (at any depth), assign to `@example/sdk-tooling`.
4. **Default**: If none of the above, assign to `@example/core`.

## Retrieved Lessons
- **Condition a takes precedence**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` always map to `@example/payments`, overriding other conditions (e.g., `@example/quality` for tests).
- **Generated/v2 directories**: These typically map to `@example/sdk-tooling` or `@example/core`, but may be overridden by condition a.
- **Test files**: Paths starting with `sdk/tests/` (but not meeting condition a) default to `@example/quality`.

## Execution Checklist
- **Check condition a**: Is the path starting with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - Yes → Label: `@example/payments` (stop evaluation).
  - No → Proceed to next condition.
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - Yes → Label: `@example/quality` (stop evaluation).
  - No → Proceed to next condition.
- **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?  
  - Yes → Label: `@example/sdk-tooling` (stop evaluation).
  - No → Proceed to default.
- **Default**: Label: `@example/core`.

## Cautions
- **Condition order is critical**: `v2` (condition d) does not override `payments` (condition a) in all cases.
- **Generated/models directories**: These may create false positives if condition a is not checked first.
- **Test files**: Files ending with `.test` or in `sdk/tests/` may require special handling if condition a is not met.

Current observations and environment feedback always override this skill.