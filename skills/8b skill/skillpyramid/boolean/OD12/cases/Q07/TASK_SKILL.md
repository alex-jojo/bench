# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on sequential condition checks, applying the first true condition's promotion or the default.

## Possible Strategies
1. Evaluate conditions in the specified order: 
   - **Condition 1**: Check if the customer has no prior orders (`a = true`).
   - **Condition 2**: Check if the order includes a store-brand item (`e = true`) and the customer is a member (`b = true`).
   - **Condition 3**: Check if the order was placed on a weekend (`f = true`).
2. If none of the conditions are met, apply the default promotion: "No promotion".

## Retrieved Lessons
- **OD-od12-h10**: Prioritize "Double points" when the customer has no prior orders (`a = true`).
- **OD-od12-h13**: Apply "CNY 20 off" for members on weekends (`b = true` and `f = true`).
- **OD-od12-h20**: Apply "Free shipping" for store-brand items on weekends (`e = true` and `f = true`).

## Execution Checklist
1. **Check Condition 1**: Is `a = true` (prior_completed_orders = 0)?  
   - Yes → Apply "Double points".  
   - No → Proceed to Condition 2.
2. **Check Condition 2**: Are `b = true` (membership is "Member") and `e = true` (store-brand item)?  
   - Yes → Apply "Free shipping".  
   - No → Proceed to Condition 3.
3. **Check Condition 3**: Is `f = true` (order_day is Saturday/Sunday)?  
   - Yes → Apply "Free shipping".  
   - No → Apply default: "No promotion".

## Cautions
- Conditions must be evaluated in the specified order.
- The default "No promotion" applies only if all conditions are false.
- Ensure the order of evaluation aligns with the task's condition structure.

Current observations and environment feedback always override this skill.