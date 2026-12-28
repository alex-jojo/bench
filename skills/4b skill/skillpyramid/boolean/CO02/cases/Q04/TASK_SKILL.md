# Determine Codeowner by File Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path based on the repository's CODEOWNERS policy by evaluating specific directory and filename conditions.

## Possible Strategies
Evaluate the file path against a set of conditions in order. If a condition is met, assign the corresponding team. If none apply, use the default team.

## Retrieved Lessons
- **Condition a**: If the path starts with `sdk/src/payments/`, the team is `@example/payments` (CO-co02-h13, CO-co02-h09).
- **Condition d**: If a directory named `v2` is present, the team is `@example/core` (CO-co02-h17), but this only applies if condition a is not met.
- **Condition e**: If a directory named `models` is present, the team is `@example/sdk-tooling` (CO-co02-h17), but this only applies if condition a is not met.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/`?  
   - For `sdk/src/payments/v1/custom/models/refund.py`, yes.  
   - **Team**: `@example/payments`.

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - No.  

3. **Check condition c**: Is there a directory named `generated`?  
   - No.  

4. **Check condition d**: Is there a directory named `v2`?  
   - No (directory is `v1`).  

5. **Check condition e**: Is there a directory named `models`?  
   - Yes, but condition a already applies.  

6. **Check condition f**: Does the filename end with `.py`?  
   - Yes, but condition a already applies.  

7. **Default**: If none of the conditions apply, use `@example/core`.  

## Cautions
- Conditions are evaluated in order: `a → b → c → d → e → f`.  
- `v2` directories override `payments` (CO-co02-h17), but only if `a` is not met.  
- `models` directories override `payments` (CO-co02-h17), but only if `a` is not met.  
- Always prioritize `sdk/src/payments/` over other conditions.  

Current observations and environment feedback always override this skill.