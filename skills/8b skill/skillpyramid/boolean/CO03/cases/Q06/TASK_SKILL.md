# SDK Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on hierarchical condition evaluation.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a) → @example/payments
2. If not, check if the path starts with `sdk/tests/` (condition b) → @example/quality
3. If not, check for `generated`, `v2`, or `models` directories at any depth (condition c/d/e) → @example/sdk-tooling
4. Default to @example/core if none of the above conditions are met

## Retrieved Lessons
- **CO-co03-h04**: Paths starting with `sdk/src/payments/` always map to @example/payments (condition a)
- **CO-co03-h08**: Condition a takes precedence over other conditions
- **CO-co03-h16**: Generated/v2 directories can create ambiguous mappings but are evaluated after condition a
- **sdk-team-ownership**: Prioritized condition evaluation is critical

## Execution Checklist
- **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
  - For `sdk/src/orders/v1/generated/models/dispatch.py`: No (directory is `orders`)
- **Check condition b**: Does the path start with `sdk/tests/`?  
  - No (starts with `sdk/src/`)
- **Check condition c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?  
  - Yes (`generated` and `models` are present)
- **Assign team**: Based on condition c/d/e → @example/sdk-tooling

## Cautions
- Condition order is strictly enforced (a > b > c/d/e)
- Generated/v2/models directories may create ambiguous mappings
- Filename suffix (.py) is only used as default if all conditions fail
- The example `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` labeled as @example/payments suggests potential rule exceptions, but current path follows standard condition evaluation

Current observations and environment feedback always override this skill.