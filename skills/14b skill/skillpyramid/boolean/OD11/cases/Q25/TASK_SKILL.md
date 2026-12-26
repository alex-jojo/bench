# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate ordered conditions composed of fact combinations to determine the first applicable promotion, prioritizing conditions in a fixed sequence.

## Possible Strategies
1. Check if the order includes a store-brand item (fact e) first, as this triggers "CNY 20 off" when true.
2. If e is false, check if the order was placed via app (c) and subtotal ≥ CNY 200 (d) to trigger "Free shipping".
3. If all conditions fail, apply the default "No promotion".

## Retrieved Lessons
- **OD-od11-h09**: Free shipping applies for app orders with ≥CNY200 subtotal. This condition (c AND d) is evaluated second if the first condition (e) is false.
- **OD-od11-h05**: CNY20 off applies when store-brand item is present (fact e). This is the first condition checked.
- **promotion-condition-evaluation**: Conditions must be evaluated in fixed order, with each fact used exactly once across conditions.

## Execution Checklist
1. **Check Condition 1**: Is fact e (store-brand item) true?  
   - In this case: Yes, "Includes a store-brand item" → Apply "CNY 20 off" immediately.
   
2. **If Condition 1 is false**: Check Condition 2 (c AND d).  
   - Here, c is false (order via Website), so skip.

3. **If Condition 2 is false**: Check Condition 3 (e.g., e AND f).  
   - Not needed here since Condition 1 was true.

4. **Default**: If all conditions fail, apply "No promotion".

## Cautions
- The order of conditions is critical: e must be evaluated first.
- Do not assume condition definitions; rely on the fixed order described in retrieved skills.
- The membership status (b) and order day (f) are irrelevant here since e is true.

Current observations and environment feedback always override this skill.