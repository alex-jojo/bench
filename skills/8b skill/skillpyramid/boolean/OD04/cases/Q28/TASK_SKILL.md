# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating conditions in sequence and applying the first true condition. If all conditions are false, use the default "No promotion".

## Possible Strategies
Evaluate conditions in the order: a (first order), e (store-brand item), f (weekend). Apply the first true condition's corresponding promotion.

## Retrieved Lessons
- **od-od04-h06**: "Double points" applies when a (first order) and e (store-brand item) are true.
- **od-od04-h10**: Weekend (f) and app (c) conditions influence promotion selection.
- **check-subtotal-threshold**: Subtotal validation for promotions (though not directly part of the three conditions).

## Execution Checklist
1. **Check if the customer has no prior orders (a):**  
   - If `prior_completed_orders == 0`, proceed to evaluate a's condition.
2. **Check if the order includes a store-brand item (e):**  
   - If `product_brands` includes a store-brand item, proceed to evaluate e's condition.
3. **Check if the order was placed on a weekend (f):**  
   - If `order_day` is Saturday or Sunday, proceed to evaluate f's condition.
4. **Default to "No promotion"** if all conditions are false.

## Cautions
- Ensure conditions are evaluated in the correct order: a → e → f.
- Subtotal thresholds (d) may influence outcomes but are not directly part of the three conditions.
- Membership status (b) is not part of the three conditions but affects other scenarios.
- If multiple conditions are true, the first one in the evaluation order takes precedence.

Current observations and environment feedback always override this skill.