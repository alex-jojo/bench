# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path patterns against prioritized conditions to select the correct team label.

## Possible Strategies
1. **Check condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/` but doesn't meet condition a, assign to `@example/quality`.
3. **Check condition c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`.
4. **Default**: If none of the above, assign to `@example/core`.

## Retrieved Lessons
- **CO-co03-h04** confirms that paths starting with `sdk/tests/payments/` (condition a) are always `@example/payments`, overriding other conditions like `@example/quality` for test files.
- **sdk-team-ownership** outlines the prioritized order: condition a > condition b > condition c/d/e > default.
- **CO-co03-h02** highlights that `v2` (condition d) may override condition a in some cases, but this is an untested exception. Prioritize condition a unless explicitly contradicted.

## Execution Checklist
- **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - Yes → Label: `@example/payments`  
  - No → Proceed to next condition  
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - Yes → Label: `@example/quality`  
  - No → Proceed to next condition  
- **Check condition c/d/e**: Does any directory component equal `generated`, `v2`, or `models`?  
  - Yes → Label: `@example/sdk-tooling`  
  - No → Proceed to default  
- **Default**: Label: `@example/core` if no conditions match.

## Cautions
- **Condition a takes precedence**: Even if a path contains `generated`, `v2`, or `models`, condition a overrides these if met.  
- **Unresolved conflicts**: The presence of `v2` (condition d) may override condition a in some cases (e.g., `CO-co03-h02`), but this is untested and should be verified.  
- **Test files**: Paths starting with `sdk/tests/` may require special handling if they meet condition a.  

Current observations and environment feedback always override this skill.