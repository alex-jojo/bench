# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions and defaults.

## Possible Strategies
Evaluate conditions in order: 
1. Check if first order (a) and store-brand item (e) for "Double points"
2. Check membership (b) and subtotal (d) for "CNY 20 off"
3. Check weekend placement (f) for "Free shipping"
If all conditions fail, default to "No promotion"

## Retrieved Lessons
- Use condition a (first order) and e (store-brand) for "Double points" when both are true
- Use membership status (b) and subtotal threshold (d) for "CNY 20 off" when both are true
- Use weekend placement (f) with subtotal validation for "Free shipping" when f is true and subtotal ≥ CNY 200
- Always verify numeric inputs for subtotal calculations

## Execution Checklist
1. Check if a = true (prior_completed_orders = 0) and e = true (product_brands contains store-brand)
   - Current a = false (prior_completed_orders = 2), e = false (third-party brands only)
2. Check if b = true (membership_status = "Member") and d = true (subtotal ≥ CNY 200)
   - Current b = false (Regular customer), d = false (subtotal = 86)
3. Check if f = true (order_day is Saturday/Sunday)
   - Current f = false (Wednesday)
4. If all conditions failed, apply default "No promotion"

## Cautions
- Ensure accurate mapping of facts to conditions
- Verify subtotal is calculated before discounts/shipping
- Do not apply promotions when conditions are partially met
- Always check numeric values for subtotal threshold
Current observations and environment feedback always override this skill.