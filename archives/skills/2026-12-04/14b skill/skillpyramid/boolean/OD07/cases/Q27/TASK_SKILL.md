# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by sequentially evaluating three conditions derived from order metadata.

## Possible Strategies
1. Evaluate conditions in the specified order: 
   - Condition 1: (a AND b) = (first order AND member status)
   - Condition 2: (c AND d) = (app channel AND subtotal ≥ CNY 200)
   - Condition 3: (e OR f) = (store-brand item OR weekend order)
2. Apply the first true condition's associated promotion.
3. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- From **promotion-evaluation-logic**: Conditions must be evaluated in sequence, with each of the six facts (a-f) used exactly once across conditions.
- From **OD-od07-h18**: "Free shipping" applies when (member status AND subtotal ≥ CNY 200), but this combination is false in the current case.
- From **OD-od07-h09**: "CNY 20 off" may apply when (e OR f) is true, but this is evaluated after condition 1.

## Execution Checklist
1. **Check Condition 1**: 
   - Confirm a = true (prior_completed_orders = 0)
   - Confirm b = true (membership_status = "Member")
   - If both true, apply the promotion mapped to Condition 1 (likely "Double points").
2. **If Condition 1 is false**, check Condition 2:
   - Confirm c = true (order_channel = "App")
   - Confirm d = true (subtotal ≥ CNY 200)
   - If both true, apply the promotion mapped to Condition 2 (likely "Free shipping").
3. **If Condition 2 is false**, check Condition 3:
   - Confirm e = true (includes store-brand item) OR f = true (weekend order)
   - If true, apply the promotion mapped to Condition 3 (likely "CNY 20 off").
4. **If all conditions are false**, apply the default "No promotion".

## Cautions
- Ensure the mapping of conditions to promotions aligns with the task's structure (not explicitly defined in the problem).
- Avoid assuming condition-label mappings not supported by the task description or historical data.
- If the order channel is "Website" (as in this case), Condition 2 (c AND d) is automatically false.

Current observations and environment feedback always override this skill.