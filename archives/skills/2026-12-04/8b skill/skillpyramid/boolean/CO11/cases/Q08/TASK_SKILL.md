# File Ownership Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components against prioritized conditions to map to one of four teams: @example/payments, @example/quality, @example/sdk-tooling, or @example/core.

## Possible Strategies
1. **Check condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check condition c/d/e**: If any directory component is `generated`, `v2`, or `models` (at any depth), evaluate further:
   - `v2` directories map to `@example/sdk-tooling`
   - `models` directories map to `@example/core`
4. **Default**: If none of the above conditions apply, assign to `@example/sdk-tooling`.

## Retrieved Lessons
- **Condition a priority**: Paths under `sdk/src/payments/` or `sdk/tests/payments/` always map to `@example/payments`, overriding other conditions (e.g., `models` or `v2` directories).
- **Condition d override**: `v2` directories map to `@example/sdk-tooling` but are secondary to condition a.
- **Condition e mapping**: `models` directories map to `@example/core` unless condition a is met.
- **Default behavior**: If no conditions match, default to `@example/sdk-tooling`.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - Yes → Label: `@example/payments`  
  - No → Proceed to next condition
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - Yes → Label: `@example/quality`  
  - No → Proceed to next condition
- **Check condition c/d/e**:  
  - If any directory is `generated`, `v2`, or `models`:  
    - `v2` → Label: `@example/sdk-tooling`  
    - `models` → Label: `@example/core`  
  - No → Default to `@example/sdk-tooling`

## Cautions
- **Condition priority**: Always evaluate conditions in strict order (a > b > c/d/e > default). Deeper directories like `models` or `v2` do not override higher-priority conditions like `payments`.
- **Filename extensions**: `.py` files (condition f) do not influence team assignment unless part of a broader directory pattern.
- **Unresolved overlap**: If a path meets multiple conditions (e.g., `sdk/src/payments/v2/models/`), condition a takes precedence over `v2` or `models`.

Current observations and environment feedback always override this skill.