# Promotion Selection Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating ordered conditions and selecting the first true condition's promotion, defaulting to "No promotion" if none apply.

## Possible Strategies
Evaluate conditions in sequence (a → b → c → d → e → f). The first true condition determines the promotion. Use the following logic:
1. If **e** (store-brand item) is the first true condition, apply "CNY 20 off" (OD-od07-h04).
2. If **d** (subtotal ≥200) is the first true condition, apply "CNY 20 off" (CNY-20-off-promotion).
3. If **a** (first order) is the first true condition, apply "CNY 20 off" (OD-od07-h17).
4. If **b** (membership) or **c** (app) is the first true condition, apply "CNY 20 off" (OD-od07-h09).
5. If **f** (weekend) is the first true condition and **b** is true, apply "Double points" (OD-od07-h11).
6. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- **OD-od07-h04**: "CNY 20 off" applies if **e** is the first true condition.
- **CNY-20-off-promotion**: "CNY 20 off" applies if **d** is the first true condition.
- **OD-od07-h17**: "CNY 20 off" applies if **a** is the first true condition.
- **OD-od07-h09**: "CNY 20 off" applies if **b** or **c** is the first true condition.
- **OD-od07-h11**: "Double points" applies if **b** and **f** are true and **b** is evaluated before **f**.

## Execution Checklist
1. **Check condition a**: Is this the customer's first order?  
   - `prior_completed_orders` = 2 → **False**.
2. **Check condition b**: Is the membership status "Member"?  
   - `membership_status` = "Regular customer" → **False**.
3. **Check condition c**: Was the order placed through the app?  
   - `order_channel` = "App" → **True**.  
   → Apply "CNY 20 off" (OD-od07-h09).
4. **Check condition d**: Is the subtotal ≥ CNY 200?  
   - `merchandise_subtotal_cny_before_discounts_excluding_shipping` = 86 → **False**.
5. **Check condition e**: Does the order include a store-brand item?  
   - `product_brands` = "Includes a store-brand item" → **True** (but **c** already triggered promotion).
6. **Check condition f**: Was the order placed on Saturday/Sunday?  
   - `order_day` = "Saturday" → **True** (but **c** already triggered promotion).

## Cautions
- **Condition precedence**: Conditions are evaluated in strict order (a → b → c → d → e → f). Even if multiple conditions are true, only the first true condition determines the promotion.
- **Overlapping rules**: If **e** (store-brand) and **c** (app) are both true, **c** takes precedence because it is evaluated earlier.
- **Default behavior**: If all conditions are false, apply "No promotion".

Current observations and environment feedback always override this skill.