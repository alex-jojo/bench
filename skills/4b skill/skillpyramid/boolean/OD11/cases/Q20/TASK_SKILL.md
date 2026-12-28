# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies promotions based on customer attributes, order content, and subtotal thresholds, using a reusable "CNY 20 off" rule for store-brand items with sufficient subtotal.

## Possible Strategies
Evaluates three conditions in order: first check if the order is a first order (a) or member (b), then check for app usage and subtotal, and finally check the day of the week. Applies the first true condition, or defaults to "No promotion".

## Retrieved Lessons
- **OD-od11-h01**: Evaluates order promotions based on membership, app usage, store-brand items, and subtotal thresholds.
- **cny-20-off-store-brand**: Applies "CNY 20 off" for store-brand items with subtotal ≥ CNY 200.
- **OD-od11-h09**: Applies "Double points" for first orders via app with subtotal ≥ CNY 200, with fallback to "CNY 20 off" for store-brand items.

## Execution Checklist
1. **Check if the order is a first order (a) or member (b)**:  
   - a = false (prior completed orders = 2)  
   - b = false (membership status = "Regular customer")  
   → Condition fails.

2. **Check if the order was placed via app (c) and subtotal ≥ CNY 200 (d)**:  
   - c = true (order_channel = "App")  
   - d = false (merchandise_subtotal_cny_before_discounts_excluding_shipping = 86)  
   → Condition fails.

3. **Check if the order was placed on Saturday/Sunday (f)**:  
   - f = false (order_day = "Wednesday")  
   → Condition fails.

## Cautions
- Ensure each fact is used exactly once across the three conditions.
- The default "No promotion" applies only when all three conditions are false.
- "CNY 20 off" requires both d (subtotal ≥ 200) and e (store-brand item) to be true, which are both false here.
- "Double points" requires a (first order), c (app), and d (subtotal ≥ 200), which are not all true.
- "Free shipping" requires f (weekend), which is false.

Current observations and environment feedback always override this skill.