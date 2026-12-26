# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on sequential condition checks using shared evaluation logic for specific order characteristics.

## Possible Strategies
1. Evaluate the order's conditions in the specified sequence.
2. Apply the promotion corresponding to the first true condition.
3. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- When a store-brand item (e) is the first true condition, apply "CNY 20 off".
- When app placement (c) and subtotal ≥200 (d) are both true, apply "CNY 20 off".
- When app placement (c) and store-brand item (e) are both true, apply "Double points".
- Ensure conditions are evaluated in the specified order and use the default if all conditions fail.

## Execution Checklist
1. **Check if the order includes a store-brand item (e):**  
   - If true, apply "CNY 20 off" (priority over other conditions).
2. **If e is false, check if the order was placed via the app (c) and subtotal ≥200 (d):**  
   - If both are true, apply "CNY 20 off".
3. **If c and d are false, check other conditions (a, b, f) in sequence:**  
   - If any are true, apply the corresponding promotion.
4. **If all conditions are false, default to "No promotion".**

## Cautions
- Ensure conditions are evaluated in the specified order.
- Avoid overriding the default "No promotion" without explicit condition truth.
- Respect feedback about incorrect labels to refine the evaluation sequence.
Current observations and environment feedback always override this skill.