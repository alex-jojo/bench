# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the evaluation of ordered conditions and the provided order details.

## Possible Strategies
Evaluate conditions in the order d > e > f > a > b > c. Apply the promotion associated with the first true condition. If no conditions are met, use the default "No promotion".

## Retrieved Lessons
- **od-od02-h09**: Apply "Double points" when app channel (c) and subtotal ≥ CNY 200 (d) are both true.
- **od-od02-h02**: Apply "Free shipping" when weekend (f) is the first true condition.
- **od-od02-h07**: Use "Free shipping" if store-brand item (e) is the first true condition.

## Execution Checklist
1. **Check Condition d (subtotal ≥ CNY 200)**:  
   - Fact: `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 86 → **False**.
2. **Check Condition e (store-brand item)**:  
   - Fact: `product_brands` = "Includes a store-brand item" → **True**.  
   - **Map to Promotion**: "Free shipping" (from od-od02-h07).
3. **Check Condition f (weekend)**:  
   - Fact: `order_day` = "Saturday" → **True** (but e is already true, so this is not evaluated).
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- **Condition Order**: Prioritize d > e > f > a > b > c. If e is true, it overrides f.
- **Feedback Rules**: "Free shipping" is explicitly ruled out by feedback if conditions conflict.
- **Default**: Use "No promotion" only if all conditions fail.

Current observations and environment feedback always override this skill.