# Team Ownership Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns the correct team to a file path based on predefined conditions and prioritization rules.

## Possible Strategies
1. **Check Condition a**: Verify if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`. If true, assign to `@example/payments`.
2. **Check Condition b**: If the path starts with `sdk/tests/` and no earlier condition matched, assign to `@example/quality`.
3. **Check Conditions c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`.
4. **Default**: If none of the above conditions apply, assign to `@example/core`.

## Retrieved Lessons
- **team-ownership-rules**: Conditions are evaluated in strict order (a → b → c/d/e → default). No overlapping conditions are allowed; each path satisfies exactly one condition. Filename extensions (e.g., `.py`) are irrelevant unless part of conditions c/d/e.

## Execution Checklist
- **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
  - For `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`: No.  
- **Check Condition b**: Does the path start with `sdk/tests/`?  
  - Yes. Assign to `@example/quality`.  
- **Check Conditions c/d/e**: Are any directory components `generated`, `v2`, or `models`?  
  - No.  
- **Default**: No conditions met?  
  - No.  

## Cautions
- Conditions must be evaluated in strict order.  
- The default applies only if all conditions fail.  
- Ensure no overlapping conditions are accidentally triggered.  

Current observations and environment feedback always override this skill.