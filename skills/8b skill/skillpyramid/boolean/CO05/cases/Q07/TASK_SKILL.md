# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating the path against priority conditions and default rules.

## Possible Strategies
1. **Check for `payments` directory** immediately after `sdk/tests/` (condition a) → maps to `@example/payments`.
2. **Check for `sdk/tests/` prefix** (condition b) → maps to `@example/core`.
3. **Check for `generated`, `v2`, or `models` directories** (conditions c/d/e) → maps to `@example/sdk-tooling`.
4. **Default to filename ending in `.py`** (condition f) → maps to `@example/quality`.

## Retrieved Lessons
- **Condition a** (payments directory) takes precedence over condition b. For example, `sdk/tests/payments/v2/...` maps to `@example/payments` (CO-co05-h10).
- **Condition b** (sdk/tests prefix) maps to `@example/core` unless overridden by condition a (CO-co05-h08).
- **Conditions c/d/e** (generated/v2/models) map to `@example/sdk-tooling` unless condition a or b is true (CO-co05-h14, CO-co05-h18).
- **Default condition f** (filename ends with `.py`) applies only if all prior conditions fail (CO-co05-h04).

## Execution Checklist
- **Check condition a**: Is the directory after `sdk/tests/` exactly `payments`?  
  - Yes → Label: `@example/payments`  
  - No → Proceed to condition b  
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - Yes → Label: `@example/core`  
  - No → Proceed to condition c/d/e  
- **Check conditions c/d/e**: Does any directory component equal `generated`, `v2`, or `models`?  
  - Yes → Label: `@example/sdk-tooling`  
  - No → Proceed to default  
- **Default**: Does the filename end with `.py`?  
  - Yes → Label: `@example/quality`  

## Cautions
- **Condition priority**: Condition a > b > c/d/e > f. Prioritize higher conditions even if lower ones might apply.  
- **Ambiguity**: Paths with multiple matching conditions (e.g., `sdk/tests/payments/v2/...`) should prioritize condition a.  
- **Edge cases**: Verify if `generated`, `v2`, or `models` directories are nested (e.g., `sdk/src/orders/v2/generated/...`), as they still trigger `@example/sdk-tooling`.  
- **Default fallback**: Only use `@example/quality` if no other conditions apply.  

Current observations and environment feedback always override this skill.