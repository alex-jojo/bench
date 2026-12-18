# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path in the SDK repository by evaluating directory structure and filename patterns against prioritized conditions.

## Possible Strategies
1. Check if the path matches the `payments` directory rule (condition a)
2. Verify if the path starts with `sdk/tests/` but not `sdk/tests/payments/` (condition b)
3. Detect presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Default to `.py` file handling (condition f) if all prior conditions fail

## Retrieved Lessons
- **sdk-team-ownership-rules**: Paths under `sdk/tests/payments/` always map to `@example/payments` regardless of deeper directories. The presence of `models` directories alone does not override this rule.

## Execution Checklist
- **Check condition a**: Is the path starting with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - Yes → Select `@example/payments`  
  - No → Proceed to next condition  

- **Check condition b**: Does the path start with `sdk/tests/` but not `sdk/tests/payments/`?  
  - Yes → Select `@example/quality`  

- **Check conditions c/d/e**: Is any directory component `generated`, `v2`, or `models`?  
  - Yes → Select `@example/sdk-tooling`  

- **Check condition f**: Does the filename end with `.py` and no prior conditions matched?  
  - Yes → Select `@example/core`  

## Cautions
- Conditions must be evaluated in strict order: a > b > (c/d/e) > f  
- Paths under `sdk/tests/payments/` always map to `@example/payments` regardless of deeper directories  
- `.py` files only default to `@example/core` if all prior conditions fail  

Current observations and environment feedback always override this skill.