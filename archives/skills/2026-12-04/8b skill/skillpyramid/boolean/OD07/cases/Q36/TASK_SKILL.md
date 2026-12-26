# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition in the evaluation sequence, defaulting to "No promotion" if none apply.

## Possible Strategies
1. Evaluate conditions in the order: a → b → c → d → e → f.
2. Apply the promotion associated with the first true condition.
3. If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- **OD-od07-h09**: Apply "CNY 20 off" if the first true condition is membership (b) or app placement (c).
- **CNY-20-off-promotion**: Apply "CNY 20 off" if the first true condition is subtotal ≥200 (d).
- **OD-od07-h11**: Apply "Double points" if membership (b) and weekend (f) are both true.
- **OD-od07-h17**: Apply "CNY 20 off" if the first true condition is a first order (a).
- **OD-od07-h04**: Apply "CNY 20 off" if the first true condition is a store-brand item (e).

## Execution Checklist
1. **Check condition a**: Is this the customer's first order?  
   - `prior_completed_orders = 2` → **False**.
2. **Check condition b**: Is the membership status "Member"?  
   - `membership_status = "Member"` → **True**.  
   - Apply "CNY 20 off" (from OD-od07-h09).
3. **Check condition c**: Was the order placed through the app?  
   - `order_channel = "App"` → **True**, but **b** already triggered the promotion.
4. **Check condition d**: Is the subtotal ≥ CNY 200?  
   - `merchandise_subtotal_cny_before_discounts_excluding_shipping = 218` → **True**, but **b** already triggered the promotion.
5. **Check condition e**: Does the order include a store-brand item?  
   - `product_brands = "Includes a store-brand item"` → **True**, but **b** already triggered the promotion.
6. **Check condition f**: Was the order placed on Saturday or Sunday?  
   - `order_day = "Wednesday"` → **False**.

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c → d → e → f).
- If multiple conditions are true, only the first one in the sequence determines the promotion.
- Default to "No promotion" if none of the conditions are met.

Current observations and environment feedback always override this skill.