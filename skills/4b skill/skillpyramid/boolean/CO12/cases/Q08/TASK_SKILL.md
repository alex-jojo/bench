# Determine File Owner by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against conditions a, b, c, d, e, and f in order, applying the first true condition. If none are true, use the default team.

## Retrieved Lessons
- **Condition a**: If the directory immediately after `sdk/tests/` is `payments`, the team is `@example/payments` (CO-co12-h09).
- **Condition b**: If the path starts with `sdk/tests/`, the team is `@example/quality` (CO-co12-h17).
- **Default**: If no conditions are met, use `@example/core` (CO-co12-h05).

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/tests/payments/`?  
   - For `sdk/tests/payments/v2/custom/models/refund.test.ts`, yes.  
   - **Team**: `@example/payments`.

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Yes, but condition a takes precedence.

3. **Check condition c**: Does the path contain a directory named `generated`?  
   - No.

4. **Check condition d**: Does the path contain a directory named `v2`?  
   - Yes, but condition a is already true.

5. **Check condition e**: Does the path contain a directory named `models`?  
   - Yes, but condition a is already true.

6. **Check condition f**: Does the filename end with `.py`?  
   - No, it ends with `.test.ts`.

## Cautions
- Conditions are evaluated in order. If multiple conditions are true, the first one in the order takes precedence.
- Ensure the path meets the criteria for each condition as described.
- If the path meets condition a, the team is `@example/payments`.
- If the path meets condition b, the team is `@example/quality`.
- If no conditions are met, the default team is `@example/core`.

Current observations and environment feedback always override this skill.