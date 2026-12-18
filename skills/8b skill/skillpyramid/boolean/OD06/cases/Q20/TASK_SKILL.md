# Promotion Selection via Ordered Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion by evaluating three conditions in sequence, each using a unique combination of the six facts (a, b, c, d, e, f), and applying the first true condition's label or the default "No promotion" if none apply.

## Possible Strategies
Evaluate the three conditions in the specified order. If any condition is true, apply its associated promotion label. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- When a customer is a first-time order (a) and a member (b), the promotion is "Double points" (OD-od06-h11). 
- Conditions involving the app (c) and subtotal (d) may trigger "CNY 20 off" or "Free shipping" (OD-od06-h18, OD-od06-h02). 
- If multiple conditions (d, e, f) are true, the promotion depends on evaluation order (OD-od06-h15). 
- The default "No promotion" applies when all conditions are false (promotion-selection-condition-order).

## Execution Checklist
1. **Check Conditions in Order**: 
   - First condition: Check if the customer has no prior orders (a) and is a member (b). If true, apply "Double points".
   - Second condition: Check if the order was placed through the app (c) and subtotal ≥ CNY 200 (d). If true, apply "CNY 20 off".
   - Third condition: Check if the order includes a store-brand item (e) or was placed on a weekend (f). If true, apply "Free shipping".
2. **Default to "No promotion"**: If all three conditions are false, select "No promotion".

## Cautions
- Conditions must be evaluated in the specified order.
- Ensure each fact (a, b, c, d, e, f) is used exactly once across the three conditions.
- The default "No promotion" is only used when all conditions are false.
- Feedback confirms or rules out specific labels but does not reveal the exact condition order.

Current observations and environment feedback always override this skill.