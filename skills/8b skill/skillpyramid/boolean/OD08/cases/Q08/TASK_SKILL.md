# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on the evaluated conditions and default.

## Possible Strategies
Evaluate the three conditions in order, using the first true condition. If all are false, use the default.

## Retrieved Lessons
- **OD-od08-h09**: If the customer's first order (a = true), the promotion is "Double points".
- **OD-od08-h17**: If the customer is a member (b = true) and placed the order via the app (c = true), the promotion is "CNY 20 off".
- **OD-od08-h20**: If the customer's first order (a = true) and membership status (b = true), "Double points" applies.

## Execution Checklist
1. **Check Condition 1**: Is the customer's first order (a = true)?  
   - If true, select "Double points".
2. **Check Condition 2**: Is the customer a member (b = true) and ordered on Saturday (f = true)?  
   - If true, select "Free shipping".
3. **Check Condition 3**: Did the customer place the order via the app (c = true) or subtotal ≥ CNY 200 (d = true)?  
   - If true, select "CNY 20 off".
4. **Default**: If all conditions are false, select "No promotion".

## Cautions
- Conditions are evaluated in order; ensure correct fact mapping to conditions.
- If multiple conditions are true, the first one in the evaluation order is selected.
- Verify that the conditions align with the provided facts (a, b, c, d, e, f) and their logical combinations.
Current observations and environment feedback always override this skill.